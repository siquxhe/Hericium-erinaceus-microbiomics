export default async ({ slidep, fs }) => {
  const deck = await slidep.open('研究稿件_答辩版.pptx');
  // P5-P9 = page indexes 4,5,6,7,8 (图页)，assets 已替换为中文版
  for (const [idx, name] of [[4,'05.slide'],[5,'06.slide'],[6,'07.slide'],[7,'08.slide'],[8,'09.slide']]) {
    const { pageIndex, slideCount } = await deck.page.replace({
      pageIndex: idx,
      dslFile: 'slides/' + name,
    });
    const receipt = JSON.stringify({ source: name, replacedIndex: idx, pageIndex, slideCount });
    fs.appendFileSync('write-progress.jsonl', receipt + '\n');
    console.log(receipt);
  }
};
