(() => {
  const get = (id) => document.getElementById(id);
  const consultationAreas = { conversa: 'Conversa', registo: 'Registo', historico: 'Histórico' };
  const referenceAreas = {
    arquitetura: { label: 'Arquitetura', pane: get('beta-architecture') },
    'por-validar': { label: 'Por Validar', pane: get('beta-validation') },
  };
  const labels = { ...consultationAreas };
  for (const [name, { label, pane }] of Object.entries(referenceAreas)) {
    if (pane) labels[name] = label;
  }
  const date = new Intl.DateTimeFormat('pt-PT', { dateStyle: 'medium', timeStyle: 'short', timeZone: 'UTC' });

  function element(tag, className, text) {
    const node = document.createElement(tag);
    node.className = className;
    if (text) node.textContent = text;
    return node;
  }

  const tabs = element('nav', 'beta-areas');
  tabs.setAttribute('aria-label', 'Áreas da consulta');
  const symbols = { conversa: '◉', registo: '≡', historico: '▱', arquitetura: '◇', 'por-validar': '✓' };
  const buttons = Object.keys(labels).map((name) => {
    const button = element('button', '');
    const glyph = element('span', 'area-icon', symbols[name]);
    glyph.setAttribute('aria-hidden', 'true');
    button.append(glyph, element('span', '', labels[name]));
    button.type = 'button';
    button.dataset.area = name;
    const pane = referenceAreas[name]?.pane;
    if (pane) button.setAttribute('aria-controls', pane.id);
    tabs.append(button);
    return button;
  });
  const sidebar = element('aside', 'clinical-sidebar');
  const wordmark = element('div', 'clinical-brand');
  wordmark.innerHTML = '<span class="clinical-symbol" aria-hidden="true">✚</span><strong>Clinical<span>.</span></strong>';
  const account = element('div', 'clinical-account');
  account.innerHTML = '<span class="account-icon" aria-hidden="true">C</span><span><strong>Área clínica</strong><small>Beta local</small></span>';
  sidebar.append(wordmark, tabs, account);
  document.body.prepend(sidebar);

  const content = document.querySelector('.content');
  const masthead = element('div', 'clinical-masthead');
  const mastheadArea = element('strong', '', 'Consulta');
  masthead.append(element('span', '', 'Espaço de trabalho'), element('span', 'clinical-mast-divider', '/'), mastheadArea);
  document.querySelector('.topbar').prepend(masthead);
  const banner = element('section', 'clinical-banner');
  banner.setAttribute('aria-labelledby', 'clinical-hero-title');
  banner.innerHTML = `
    <div class="clinical-hero-copy">
      <p class="clinical-patient"><span aria-hidden="true"></span> <strong id="clinical-active-patient"></strong></p>
      <h1 id="clinical-hero-title">Acompanhar<br>a consulta.</h1>
      <p>Medicação e alergias, com acesso às fontes em cada registo.</p>
    </div>
    <div class="clinical-scene" aria-hidden="true">
      <div class="scene-world">
        <div class="scene-orbit orbit-one"></div>
        <div class="scene-orbit orbit-two"></div>
        <div class="scene-orbit orbit-three"></div>
        <div class="scene-surface surface-back"></div>
        <div class="scene-surface surface-middle"></div>
        <div class="scene-surface surface-front">
          <strong>✚</strong><i></i><i></i><i></i>
        </div>
        <div class="scene-bead bead-one"></div><div class="scene-bead bead-two"></div>
      </div>
    </div>`;
  content.prepend(banner);
  const patientPicker = element('div', 'beta-patient-picker');
  const patientLabel = element('label', '', 'Utente');
  patientLabel.htmlFor = 'beta-patient-select';
  const patientSelect = element('select', '');
  patientSelect.id = patientLabel.htmlFor;
  patientSelect.disabled = true;
  patientPicker.hidden = true;
  const patientSearch = element('input', '');
  patientSearch.type = 'search';
  patientSearch.placeholder = 'Pesquisar por código';
  patientSearch.setAttribute('aria-label', 'Pesquisar utente');
  const patientCount = element('output', 'beta-patient-count');
  patientCount.setAttribute('aria-live', 'polite');
  patientPicker.append(patientLabel, patientSearch, patientSelect, patientCount);
  banner.after(patientPicker);

  function showPatients(patients, active) {
    const search = patientSearch.value.trim().toLocaleLowerCase('pt-PT');
    const matches = patients.filter(patient => patient.label.toLocaleLowerCase('pt-PT').includes(search)
      || patient.code.toLowerCase().includes(search));
    patientSelect.replaceChildren();
    if (!matches.some(patient => patient.code === active)) {
      const placeholder = new Option(matches.length ? 'Selecionar utente' : 'Nenhum utente encontrado', '', true, true);
      placeholder.disabled = true;
      patientSelect.add(placeholder);
    }
    for (const patient of matches) {
      patientSelect.add(new Option(patient.label, patient.code, false, patient.code === active));
    }
    patientCount.textContent = matches.length === 1 ? '1 ficha' : matches.length + ' fichas';
  }
  patientSelect.addEventListener('change', () => {
    const chosen = patientSelect.value;
    patientSelect.value = workspacePatient;
    if (!chosen || chosen === workspacePatient || !window.dispatchEvent(new Event('clinical:patient-change', {cancelable: true}))) {
      return;
    }
    const url = new URL(location.href);
    url.searchParams.set('utente', chosen);
    url.hash = 'conversa';
    location.assign(url.href);
  });
  const scene = banner.querySelector('.clinical-scene');
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  scene.addEventListener('pointermove', (event) => {
    if (motion.matches || event.pointerType !== 'mouse') return;
    const bounds = scene.getBoundingClientRect();
    scene.style.setProperty('--look-x', ((event.clientX - bounds.left) / bounds.width - .5) * 24 + 'deg');
    scene.style.setProperty('--look-y', ((event.clientY - bounds.top) / bounds.height - .5) * -18 + 'deg');
  });
  scene.addEventListener('pointerleave', () => {
    scene.style.removeProperty('--look-x');
    scene.style.removeProperty('--look-y');
  });

  function layout(container, parts) {
    const grid = element('div', 'beta-workspace-grid');
    for (const name of Object.keys(consultationAreas)) {
      const pane = element('section', 'beta-pane');
      pane.dataset.area = name;
      pane.setAttribute('aria-label', labels[name]);
      pane.append(element('h2', 'beta-pane-title', labels[name]), ...parts[name]);
      grid.append(pane);
    }
    container.append(grid);
    return grid;
  }

  const transcript = get('audio-segments').closest('section');
  const audio = get('audio-workspace');
  const replay = get('replay-mode');
  const sourceDialog = element('dialog', 'beta-source-dialog');
  const sourceTitle = element('h2', '', 'Fonte');
  sourceTitle.id = 'beta-source-title';
  sourceDialog.setAttribute('aria-labelledby', sourceTitle.id);
  const sourceDate = element('p', 'beta-source-date');
  const sourceText = element('blockquote', '');
  const sourceClose = element('button', '', 'Fechar');
  sourceClose.type = 'button';
  sourceClose.addEventListener('click', () => sourceDialog.close());
  sourceDialog.append(sourceTitle, sourceDate, sourceText, sourceClose);
  document.body.append(sourceDialog);
  let sourceFocus;
  sourceDialog.addEventListener('close', () => sourceFocus?.focus());

  function formatDate(value) {
    const parsed = new Date(value ?? '');
    return Number.isNaN(parsed.getTime()) ? '' : date.format(parsed) + ' UTC';
  }

  function sourceBrowser() {
    const wrapper = element('div', 'beta-source-browser');
    const desktopStack = element('div', 'beta-source-stage');
    desktopStack.setAttribute('aria-hidden', 'true');
    const stack = element('div', 'beta-source-stack');
    desktopStack.append(stack);
    const empty = element('p', 'beta-source-empty', 'As fontes disponíveis surgem enquanto a consulta decorre.');
    const list = element('ul', 'beta-source-list');
    wrapper.append(empty, desktopStack, list);
    desktopStack.hidden = true;
    let drag;
    let ignoreClick = false;
    desktopStack.addEventListener('pointerdown', (event) => {
      drag = { x: event.clientX, y: event.clientY };
      ignoreClick = false;
    });
    desktopStack.addEventListener('pointermove', (event) => {
      if (!drag || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      const dx = event.clientX - drag.x;
      const dy = event.clientY - drag.y;
      if (Math.abs(dx) + Math.abs(dy) > 7) ignoreClick = true;
      stack.style.setProperty('--tilt-x', Math.max(-20, Math.min(20, -dy / 4)) + 'deg');
      stack.style.setProperty('--tilt-y', Math.max(-26, Math.min(26, dx / 4)) + 'deg');
    });
    function resetTilt() {
      drag = undefined;
      stack.style.removeProperty('--tilt-x');
      stack.style.removeProperty('--tilt-y');
    }
    for (const event of ['pointerup', 'pointercancel', 'pointerleave']) {
      desktopStack.addEventListener(event, resetTilt);
    }
    return {
      wrapper,
      render(notes) {
        const recent = notes.length
          ? [...notes].sort((a, b) => (b.available_at ?? '').localeCompare(a.available_at ?? ''))
          : [];
        empty.hidden = recent.length > 0;
        desktopStack.hidden = recent.length === 0;
        stack.replaceChildren();
        list.replaceChildren();
        recent.forEach((note, index) => {
          const label = note.title ?? (note.topic ? 'Nota de ' + note.topic.toLowerCase() : 'Nota clínica') + ' · ' + (note.note_id ?? index + 1);
          const timestamp = formatDate(note.available_at);
          const row = element('li', '');
          const button = element('button', 'beta-source-link');
          button.type = 'button';
          button.append(element('strong', '', label), element('span', '', timestamp));
          function openNote() {
            sourceFocus = button;
            sourceTitle.textContent = label;
            sourceDate.textContent = timestamp ? 'Disponível desde ' + timestamp : 'Data por confirmar';
            sourceText.textContent = note.text ?? note.plain_language ?? '';
            sourceDialog.showModal();
            sourceClose.focus();
          }
          button.addEventListener('click', openNote);
          row.append(button);
          list.append(row);
          if (index < 3) {
            const layer = element('div', 'beta-source-layer');
            layer.style.setProperty('--depth', index);
            layer.addEventListener('click', () => { if (!ignoreClick) openNote(); });
            stack.append(layer);
          }
        });
      },
    };
  }

  const audioSources = sourceBrowser();
  const replaySources = sourceBrowser();
  const contexts = {};
  const retrievedNotes = { audio: [], replay: [] };
  function contextCard() {
    const card = element('section', 'beta-context-card');
    card.hidden = true;
    return card;
  }
  const audioContext = contextCard();
  const replayContext = contextCard();

  function displayHistory(mode) {
    const context = contexts[mode];
    const browser = mode === 'audio' ? audioSources : replaySources;
    const card = mode === 'audio' ? audioContext : replayContext;
    const notes = new Map((context?.notes ?? []).map((note) => [note.note_id, note]));
    for (const note of retrievedNotes[mode]) {
      if (!notes.has(note.note_id)) notes.set(note.note_id, note);
    }
    browser.render([...notes.values()]);
    if (!context) return;
    const count = context.allergies;
    const summary = element('dl', 'beta-context-summary');
    summary.append(
      element('dt', '', 'Medicação'),
      element('dd', '', context.medication ? context.medication + ' registos de medicação disponíveis.' : 'Sem registos de medicação disponíveis.'),
      element('dt', '', 'Alergias'),
      element('dd', '', count ? count + (count === 1 ? ' registo histórico por confirmar.' : ' registos históricos por confirmar.') : 'Informação por confirmar.'),
    );
    const sourceLink = element('button', 'beta-transcript-link', 'Ver notas do histórico');
    sourceLink.type = 'button';
    sourceLink.addEventListener('click', () => {
      showArea('historico', true);
      browser.wrapper.scrollIntoView({ block: 'nearest' });
      browser.wrapper.querySelector('button')?.focus({ preventScroll: true });
    });
    card.replaceChildren(element('h3', '', 'Contexto do histórico'), summary, sourceLink);
    card.hidden = false;
  }
  const audioGrid = layout(audio, {
    conversa: [get('audio-new').parentElement, get('written-consultation'), get('audio-status'), get('audio-models'), transcript, get('audio-revisions')],
    registo: [audioContext, get('audio-filter'), get('audio-report-panel')],
    historico: [audioSources.wrapper, get('audio-sources'), get('audio-help')],
  });
  const replayGrid = layout(replay, {
    conversa: [get('workspace').querySelector('.scenario-section'), get('next').parentElement, get('request-status'),
      get('consultation-heading').closest('section')],
    registo: [replayContext, get('assessment-card'), get('export-card'), get('audit-card')],
    historico: [replaySources.wrapper, get('support')],
  });

  const validationForm = referenceAreas['por-validar'].pane?.querySelector('form');
  if (validationForm) {
    const answers = [...validationForm.querySelectorAll('input[type="radio"]')];
    const total = validationForm.querySelectorAll('fieldset').length;
    const progress = get('beta-validation-progress');
    const clear = get('beta-validation-clear');
    const answerKey = (name) => 'clinical-beta-validation:' + name;

    for (const answer of answers) {
      answer.checked = sessionStorage.getItem(answerKey(answer.name)) === answer.value;
    }

    function updateValidationProgress() {
      const count = [...new FormData(validationForm).keys()].length;
      progress.value = count + ' de ' + total + ' respondidas';
      clear.hidden = count === 0;
    }

    validationForm.addEventListener('change', ({ target }) => {
      sessionStorage.setItem(answerKey(target.name), target.value);
      updateValidationProgress();
    });
    clear.addEventListener('click', () => {
      for (const answer of answers) {
        if (answer.checked) sessionStorage.removeItem(answerKey(answer.name));
      }
      validationForm.reset();
      updateValidationProgress();
      answers[0]?.focus({ preventScroll: true });
    });
    updateValidationProgress();
  }

  function showArea(name, updateAddress = false) {
    if (!Object.hasOwn(labels, name)) name = 'conversa';
    const pane = referenceAreas[name]?.pane;
    const previous = content.dataset.area;
    const layoutChanged = name !== previous && (pane || referenceAreas[previous]?.pane);
    content.dataset.area = name;
    for (const { pane: referencePane } of Object.values(referenceAreas)) {
      if (referencePane) referencePane.hidden = referencePane !== pane;
    }
    mastheadArea.textContent = pane ? labels[name] : 'Consulta';
    audioGrid.dataset.active = replayGrid.dataset.active = name;
    for (const button of buttons) button.setAttribute('aria-pressed', String(button.dataset.area === name));
    if (updateAddress) {
      history.replaceState(null, '', location.pathname + location.search + '#' + name);
      if (layoutChanged) window.scrollTo(0, 0);
    }
  }
  for (const button of buttons) button.addEventListener('click', () => showArea(button.dataset.area, true));
  const hashAreas = { '#support': 'historico', '#assessment-card': 'registo', '#export-card': 'registo' };
  addEventListener('hashchange', () => showArea(hashAreas[location.hash] ?? location.hash.slice(1)));
  get('next').addEventListener('click', () => {
    if (lastState && lastState.step === lastState.total) showArea('registo');
  }, true);
  document.addEventListener('click', (event) => {
    const anchor = event.target.closest('a[href^="#"]');
    if (anchor?.hash === '#support') showArea('historico');
    if (anchor?.hash === '#assessment-card') showArea('registo');
  }, true);

  window.addEventListener('clinical:history-state', ({ detail }) => {
    contexts.audio = detail;
    displayHistory('audio');
  });
  window.addEventListener('clinical:audio-state', ({ detail }) => {
    retrievedNotes.audio = detail.analysis?.notes ?? [];
    displayHistory('audio');
    const facts = detail.analysis?.clinical_filter?.clinical ?? [];
    const editors = get('audio-facts').querySelectorAll('.audio-fact');
    facts.forEach((_, index) => {
      const editor = editors[index];
      if (!editor) return;
      const button = element('button', 'beta-transcript-link', 'Abrir fala de origem');
      button.type = 'button';
      button.addEventListener('click', () => {
        const segmentId = editor.querySelector('[data-field="segment_id"]').value;
        const segment = [...get('audio-segments').children].find((node) => node.dataset.id === segmentId);
        if (!segment) return;
        showArea('conversa', true);
        get('audio-segments').querySelector('.beta-source-selected')?.classList.remove('beta-source-selected');
        segment.classList.add('beta-source-selected');
        segment.scrollIntoView({ block: 'center' });
        segment.querySelector('textarea').focus({ preventScroll: true });
      });
      editor.append(button);
    });
  });
  window.addEventListener('clinical:replay-state', ({ detail }) => {
    if (detail.historical_context) contexts.replay = detail.historical_context;
    retrievedNotes.replay = detail.notes ?? [];
    displayHistory('replay');
  });

  const modeKey = 'clinical-consultation-mode';
  for (const mode of ['audio', 'replay']) {
    get('mode-' + mode).addEventListener('click', () => sessionStorage.setItem(modeKey, mode));
  }
  Promise.all([workspaceReady, scenariosReady]).then(([saved]) => {
    if (!saved) return;
    get('clinical-active-patient').textContent = saved.patient?.label ?? 'Utente sintético V01';
    if (saved.patient) {
      showPatients(saved.patients, saved.patient.code);
      patientSearch.addEventListener('input', () => showPatients(saved.patients, saved.patient.code));
      patientPicker.hidden = false;
      patientSelect.disabled = false;
    }
    contexts.audio = saved.context.audio;
    contexts.replay ??= saved.context.replay;
    displayHistory('audio');
    displayHistory('replay');
    if (saved.replay && sessionStorage.getItem(modeKey) === 'replay') get('mode-replay').click();
  });

  const controls = get('audio-new').parentElement;
  const captureTitle = element('div', 'clinical-capture-title');
  captureTitle.innerHTML = '<span class="capture-symbol" aria-hidden="true">●</span><div><strong>Microfone</strong><small id="clinical-capture-state">Pronto para iniciar</small></div>';
  controls.prepend(captureTitle);
  const captureState = get('clinical-capture-state');
  function updateRecording() {
    const active = audio.dataset.recording === 'true';
    banner.classList.toggle('clinical-listening', active);
    captureState.textContent = active ? 'A captar a conversa' : 'Microfone desligado';
  }
  updateRecording();
  new MutationObserver(updateRecording).observe(audio, { attributes: true, attributeFilter: ['data-recording'] });

  const logout = element('button', 'beta-logout', 'Terminar sessão');
  logout.type = 'button';
  const logoutStatus = element('span', 'beta-logout-status');
  logoutStatus.setAttribute('role', 'status');
  logout.addEventListener('click', async () => {
    logout.disabled = true;
    get('audio-stop').click();
    try {
      const response = await fetch('/api/beta/logout', { method: 'POST' });
      if (response.ok || response.status === 401) {
        location.replace('/');
        return;
      }
      throw new Error();
    } catch {
      logoutStatus.textContent = 'Não foi possível terminar sessão. Tente novamente.';
      logout.disabled = false;
    }
  });
  document.querySelector('.top-meta').append(logoutStatus, logout);
  get('mode-replay').textContent = 'Experimentar demonstração';
  get('mode-replay').hidden = workspacePatient !== 'V01';
  get('mode-audio').textContent = 'Consulta por áudio ou texto';
  get('audio-start').textContent = 'Iniciar captação';
  get('audio-stop').textContent = 'Terminar captação';
  get('audio-title').textContent = 'Consulta por áudio ou texto';
  get('audio-title').nextElementSibling.textContent = 'Grava ou escreve a conversa para analisar as falas e preparar o registo.';
  get('audio-segments').closest('section').querySelector('h3').textContent = 'Transcrição';
  get('audio-filter').querySelector('h3').textContent = 'Extrações clínicas';
  get('audio-report-panel').querySelector('h3').textContent = 'Relatório final';
  addEventListener('pageshow', (event) => { if (event.persisted) location.reload(); });
  showArea(hashAreas[location.hash] ?? location.hash.slice(1));
})();
