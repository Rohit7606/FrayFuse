// Run via Ego Lite with an empty local output directory and the synthetic demo running.
const task = await createTaskSpace('FrayFuse captures')
const p = task.page('p1')
const dir = (await import('node:fs/promises')).mkdtemp
const output = await dir((await import('node:os')).tmpdir() + '/frayfuse-')
await (async(width,height)=>p.cdp('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false}))(1680,1060)
const step = n => p.click('loc=role:button[name*="0'+n+' "]')
const ready = text => p.waitForFunction(t => document.body.innerText.includes(t), text, {timeout:15000})
async function shot(name) {
  // Allow the graph camera and its secondary focus transition to settle.
  await p.waitForFunction(() => !document.getAnimations().some(a => a.effect.getTiming().iterations !== Infinity && a.playState === 'running'))
  await p.evaluate(async () => {
    await document.fonts.ready
    const canvas = document.querySelector("canvas")
    let previous, count = 0
    for (let frame = 0; frame < 220; frame++) {
      await new Promise(requestAnimationFrame)
      if (frame % 6) continue
      const pixels = canvas.toDataURL()
      count = pixels === previous ? count + 1 : 0
      if (count >= 5 && frame > 95) break
      previous = pixels
    }
  })
  console.log(await p.screenshot({path:output+"/"+name+'.png'}))
}
await p.goto("http://localhost:5173/")
await ready("live engine · synthetic")
await ready("412 companies")
await shot("network")
await step(3)
await ready("synthetic example").catch(()=>ready("SYNTHETIC EXAMPLE"))
await shot("evidence")
await p.keyboard.press("Escape")
await step(4)
await ready("Hop 2")
await shot("stress")
await step(5)
await ready("N042")
await shot("ranking")
await p.click('loc=role:button[name*="N042"]')
await ready("What drives it")
await shot("supplier")
await step(7)
await ready("Release ₹2.04")
await shot("decision")
await p.click('loc=role:button[name*="Release ₹"]')
await ready("Turn it off")
await shot("intervention")
await step(8)
await p.click('loc=role:button[name="₹4.1 cr"]')
await p.click('loc=role:button[name*="Auto-allocate ₹4.1"]')
await ready("₹4.10 cr across 5 suppliers")
await shot("allocation")
console.log(output)
