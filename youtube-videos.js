(() => {
  for (const button of document.querySelectorAll('[data-youtube-embed]')) {
    button.addEventListener('click', () => {
      const id = button.dataset.youtubeEmbed;
      if (!/^[\w-]{11}$/.test(id)) return;
      const iframe = document.createElement('iframe');
      iframe.src = `https://www.youtube-nocookie.com/embed/${id}?autoplay=1`;
      iframe.title = button.dataset.videoTitle || 'SafeVR video';
      iframe.allow = 'accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture; web-share';
      iframe.allowFullscreen = true;
      iframe.referrerPolicy = 'strict-origin-when-cross-origin';
      button.parentElement.replaceChildren(iframe);
      iframe.focus();
    });
  }
})();
