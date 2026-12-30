// Interactive climbing-formwork cycle in the hero.
(() => {
  const rig = document.querySelector('.rig');
  if (!rig) return;

  const GROUND = 520, LIFT = 60, FIRST = 2, LAST = 5;
  const play = rig.querySelector('#rig-play');
  const count = rig.querySelector('#rig-lift');
  const pier = rig.querySelector('.rig-concrete');
  const climber = rig.querySelector('.rig-climber');
  const joints = rig.querySelector('.rig-joints');

  let stage = 0;
  let lifts = FIRST;
  let playing = !matchMedia('(prefers-reduced-motion: reduce)').matches;
  let visible = true;
  let timer;

  function go(next) {
    // Leaving "climb" at full height starts the pier again.
    if (stage === 3 && next === 0 && lifts >= LAST) lifts = FIRST;
    if (next === 3) lifts += 1;
    stage = next;

    rig.dataset.stage = stage;
    pier.setAttribute('y', GROUND - lifts * LIFT);
    pier.setAttribute('height', lifts * LIFT);
    // One joint line between each pair of completed lifts.
    joints.setAttribute('d', Array.from({ length: lifts - 1 }, (_, i) => `M180 ${GROUND - (i + 1) * LIFT}h120`).join(''));
    climber.style.transform = `translateY(${GROUND - lifts * LIFT}px)`;
    // While climbing, the finished lift still counts as the current one.
    count.textContent = stage === 3 ? lifts : lifts + 1;
  }

  function schedule() {
    clearTimeout(timer);
    play.textContent = playing ? 'Pause' : 'Play';
    if (playing && visible) {
      timer = setTimeout(() => { go((stage + 1) % 4); schedule(); }, 2400);
    }
  }

  play.addEventListener('click', () => { playing = !playing; schedule(); });

  new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    schedule();
  }).observe(rig);

  go(0);
  schedule();
})();
