const loader=window.__DECKY_SECRET_INTERNALS_DO_NOT_USE_OR_YOU_WILL_BE_FIRED_deckyLoaderAPIInit;
const api=loader.connect(2,"AllyKeys");
const preview=api.callable("preview");
const h=SP_JSX.jsx;
const applyLanguage=api.callable("set_language");
const key="AllyKeys.language";
const choices=["auto","zh","en"];
let selected=localStorage.getItem(key);
if(!choices.includes(selected))selected="auto";
const resolve=choice=>choice==="auto"?(/^zh(-cn|-hans|-sg|$)/i.test(document.documentElement.lang||navigator.language)?"zh":"en"):choice;
const words={
 zh:{title:"Ally 快捷键",lang:"语言",auto:"跟随 Steam",tip:"长按右侧 ROG 键查看快捷键，松开关闭。短按打开快捷设置。",preview:"预览当前布局",info:"点预览右下角的「关闭」返回。游戏内改键可能不会显示。",err:"暂时无法连接插件，请重试。"},
 en:{title:"Ally Shortcuts",lang:"Language",auto:"Use Steam language",tip:"Hold the right ROG button to view shortcuts. Release to close. Tap for Quick Access.",preview:"Preview current layout",info:"Tap Close in the lower right to return. In-game bindings may differ.",err:"Could not connect to AllyKeys. Try again."}
};
function useLanguage(){
 const [choice,update]=SP_REACT.useState(selected);
 SP_REACT.useEffect(()=>{const change=()=>update(selected);window.addEventListener("allykeys-language",change);return ()=>window.removeEventListener("allykeys-language",change)},[]);
 return [choice,words[resolve(choice)]];
}
function Title(){return h("div",{className:DFL.staticClasses.Title,children:useLanguage()[1].title})}
let opening=false;
function Panel(){
 const [choice,t]=useLanguage();
 const [error,set]=SP_REACT.useState(false);
 const choose=async({data})=>{
  if(!choices.includes(data))return;
  try{
   if(!await applyLanguage(resolve(data)))throw Error();
   localStorage.setItem(key,data);
   selected=data;window.dispatchEvent(new Event("allykeys-language"));set(false);
  }catch{set(true)}
 };
 return h("div",{style:{padding:"8px 16px",lineHeight:1.5},children:[
  h(DFL.DropdownItem,{layout:"below",label:t.lang,rgOptions:choices.map((data,i)=>({data,label:[t.auto,"简体中文","English"][i]})),selectedOption:choice,onChange:choose}),
  h("p",{children:t.tip}),
  h(DFL.ButtonItem,{layout:"below",onClick:async()=>{
    if(opening)return;
    opening=true;
    try{
    if(!await applyLanguage(resolve(selected)))throw Error();
    set(false);DFL.Navigation.CloseSideMenus();
    if(!await preview())throw Error();
  }catch{set(true)}finally{setTimeout(()=>{opening=false},900)}},children:t.preview}),
  h("p",{style:{opacity:.8,fontSize:13},children:error?t.err:t.info})
 ]});
}
export default ()=>{applyLanguage(resolve(selected)).catch(()=>{});return ({name:"AllyKeys",titleView:h(Title,{}),icon:h("svg",{viewBox:"0 0 24 24",width:"1em",height:"1em",fill:"none",stroke:"currentColor",strokeWidth:2,children:h("path",{d:"M6 5h12q3 0 4 12q0 4-6-1H8q-6 5-6 1Q3 5 6 5ZM5 11h6m-3-3v6m7-2h2m0-3h2"})}),content:h(Panel,{}),onDismount(){}});};
