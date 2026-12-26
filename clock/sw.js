// 인터넷이 되면 최신 화면을 받고, 안 되면 마지막으로 받은 화면을 보여 줌
var NAME='chargeclock';
self.addEventListener('install',function(e){self.skipWaiting();e.waitUntil(caches.open(NAME).then(function(c){return c.add('./')}))});
self.addEventListener('activate',function(e){e.waitUntil(self.clients.claim())});
self.addEventListener('fetch',function(e){
  if(e.request.method!=='GET')return;
  e.respondWith(fetch(e.request,{cache:'no-cache'}).then(function(r){
    if(r.ok){var copy=r.clone();caches.open(NAME).then(function(c){c.put(e.request,copy)})}
    return r;
  }).catch(function(){return caches.match(e.request,{ignoreSearch:true})}));
});
