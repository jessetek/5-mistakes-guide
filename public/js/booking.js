/* Booking calendar, loaded only when its section is about a screen and a half away.
   Why not loading="lazy": HighLevel's form_embed.js parks the iframe at left:-9999px until it has loaded,
   so a lazy iframe never comes "near the screen" and the calendar stays blank forever.
   Here the iframe src and the script start together, and the wrapper holds the height so the page doesn't jump. */
(function(){
  var frames=[].slice.call(document.querySelectorAll('iframe[data-booking]'));
  if(!frames.length)return;
  function start(f){
    if(f.src)return;
    f.parentNode.style.minHeight=f.offsetHeight+'px';
    f.src=f.getAttribute('data-booking');
    if(!document.querySelector('script[src*="form_embed.js"]')){
      var s=document.createElement('script');s.src='https://api.jtek.pro/js/form_embed.js';document.body.appendChild(s);
    }
  }
  if(!('IntersectionObserver' in window)){frames.forEach(start);return}
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){io.unobserve(e.target);start(e.target.querySelector('iframe[data-booking]'))}})},{rootMargin:'1200px 0px'});
  frames.forEach(function(f){io.observe(f.parentNode)});
})();
