import unittest,sys,tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from article_txt import parse
from check_toc import check
class WriterTocTests(unittest.TestCase):
    def article(self,entries,faq='FAQ'):
        return {'blocks':[{'kind':'h','level':1,'text':'Title'},{'kind':'h','level':2,'text':'Contents'}]+[{'kind':'p','text':t} for t in entries]+[{'kind':'h','level':2,'text':faq},{'kind':'h','level':3,'text':'Question?'},{'kind':'p','text':'Answer'},{'kind':'h','level':2,'text':'Conclusion'}]}
    def test_complete(self):
        for faq in ['FAQ','FAQs','Frequently Asked Questions','常見問題','常见问题']:
            self.assertIn('verified',check(self.article([faq,'Question?','Conclusion'],faq)))
    def test_reject_missing_question_conclusion_and_prefix(self):
        for entries in [['FAQ','Conclusion'],['FAQ','Question?'],['- FAQ','Question?','Conclusion'],['FAQ','Question?','Conclusion / CTA']]:
            with self.assertRaises(ValueError):check(self.article(entries))
    def test_optional_vs_required(self):
        article={'blocks':[{'kind':'h','level':1,'text':'Title'}]}
        self.assertIn('not required',check(article))
        with self.assertRaises(ValueError):check(article,True)
    def test_txt_contract_compatibility(self):
        with tempfile.TemporaryDirectory(dir=Path.cwd()) as d:
            p=Path(d)/'article.txt';p.write_text('Format: article-txt-v1\nArticle-ID: test\nLanguage: en\nMeta title: Test\nMeta description: Test\n=== BODY ===\nH1: Title\n\nH2: Contents\n\nFAQ\n\nQuestion?\n\nConclusion\n\nH2: FAQ\n\nH3: Question?\n\nAnswer\n\nH2: Conclusion\n\nEnd\n')
            self.assertIn('verified',check(parse(p),True))
if __name__=='__main__':unittest.main()
