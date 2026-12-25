import asyncio,os,subprocess
from pathlib import Path
import decky,json
UNIT="allykeys-preview.service"
runtime=f'/run/user/{os.getuid()}'
ENV=dict(os.environ,XDG_RUNTIME_DIR=runtime,DBUS_SESSION_BUS_ADDRESS=f'unix:path={runtime}/bus')
def control(*args):
    return subprocess.run(['/usr/bin/systemctl','--user',*args,UNIT],env=ENV,timeout=5).returncode==0
class Plugin:
    async def _main(self):
        self.closing=False
        self.job=asyncio.create_task(self.watch())
    async def watch(self):
        while not self.closing:
            try:
                script=Path(os.environ['DECKY_PLUGIN_DIR'])/'overlay.py'
                cmd=['/usr/bin/systemd-run','--user','--collect','--wait','--quiet','--unit='+UNIT,'--property=TimeoutStopSec=4','--setenv=PYTHONNOUSERSITE=1','/usr/bin/python3','-u',str(script),str(os.getpid())]
                self.child=subprocess.Popen(cmd,env=ENV)
                await asyncio.to_thread(self.child.wait)
            except Exception as e:decky.logger.error(str(e))
            if not self.closing:await asyncio.sleep(6)
    async def set_language(self,language):
        if language not in ('zh','en'):return False
        target=Path(ENV['XDG_RUNTIME_DIR'])/'allykeys-language'
        tmp=target.with_suffix('.tmp')
        tmp.write_text(language)
        tmp.replace(target)
        return True
    async def preview(self):
        return await asyncio.to_thread(control,'kill','--signal=SIGUSR1','--kill-whom=main')
    async def _unload(self):
        self.closing=True
        await asyncio.to_thread(control,'stop')
        if hasattr(self,'job'):self.job.cancel()
