// Run from the repo root with Node 24 and sharp 0.35 available.
// Pass the directory containing the eight live capture PNGs.
const sharp = require('sharp')
const path = require('node:path')
const fs = require('node:fs')
const out = 'docs/assets'
fs.mkdirSync(out, { recursive: true })

async function gallery(input) {
  const frames = []
  const width = 840, height = 530
  for (const name of ['network','evidence','stress','ranking','supplier','decision','intervention','allocation']) {
    const source = sharp(path.join(input, name + '.png'))
    const meta = await source.metadata()
    if (meta.width !== width * 2 || meta.height !== height * 2) throw Error('Expected 1680 × 1060 for ' + name)
    await source.clone().webp({quality: 91}).toFile(out + '/' + name + '.webp')
    const small = source.clone().resize(width)
    await small.clone().webp({quality: 84}).toFile(out + '/' + name + '-preview.webp')
    frames.push(await small.removeAlpha().raw().toBuffer())
  }
  const raw = { width, height: height * frames.length, channels: 3, pageHeight: height }
  await sharp(Buffer.concat(frames), {raw})
    .gif({loop: 0, delay: [2000,2800,2800,2400,2400,1800,3000,3200], colours: 96})
    .toFile(out + '/walkthrough.gif')
}
gallery(process.argv[2]).catch(error => { console.error(error); process.exitCode = 1 })
