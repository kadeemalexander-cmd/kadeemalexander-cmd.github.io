(() => {
  const context = document.modelContext;
  if (!context?.registerTool) return;
  const lifecycle = new AbortController();
  const projects = document.body.dataset.projects.split(' ');
  try {
    Promise.resolve(context.registerTool({
      name: 'read_portfolio_page',
      title: 'Read this portfolio page',
      description: 'Read the current portfolio story and discover the available project pages.',
      inputSchema: { type: 'object', properties: {}, additionalProperties: false },
      annotations: { readOnlyHint: true, untrustedContentHint: false },
      execute(input) {
        if (!input || typeof input !== 'object' || Array.isArray(input) || Object.keys(input).length) throw new Error('Expected an empty object.');
        return { title: document.title, text: document.querySelector('main')?.innerText || '', projects: projects.map(slug => ({ slug, path: `/${slug}/` })) };
      }
    }, { signal: lifecycle.signal })).catch(() => {});
  } catch (_) {}
  window.addEventListener('pagehide', () => lifecycle.abort(), { once: true });
})();
