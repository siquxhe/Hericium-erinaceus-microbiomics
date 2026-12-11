export default async ({ slidep, fs }) => {
  const deck = await slidep.open('研究稿件_答辩版.pptx');
  for (const name of ['08.slide', '09.slide', '10.slide']) {
    const { pageIndex, slideCount } = await deck.page.append({
      dslFile: 'slides/' + name,
    });
    const receipt = JSON.stringify({ source: name, pageIndex, slideCount });
    fs.appendFileSync('write-progress.jsonl', receipt + '\n');
    console.log(receipt);
  }
};
