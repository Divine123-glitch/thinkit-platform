import React,{useEffect,useState} from 'react';
import {createRoot} from 'react-dom/client';
import Admin from './Admin';
import PublicSite from './PublicSite';
import './style.css';
import './theme.css';
function Root(){
 const [theme,setTheme]=useState(()=>localStorage.getItem('thinkit-theme')||'dark');
 useEffect(()=>{document.documentElement.dataset.theme=theme;localStorage.setItem('thinkit-theme',theme)},[theme]);
 const toggle=()=>setTheme(value=>value==='dark'?'light':'dark');
 return window.location.pathname.startsWith('/admin')?<Admin theme={theme} onToggleTheme={toggle}/>:<PublicSite theme={theme} onToggleTheme={toggle}/>;
}
createRoot(document.getElementById('root')).render(<Root/>);
