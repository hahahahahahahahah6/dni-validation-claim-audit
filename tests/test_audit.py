import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from dni_validation_claim_audit.audit import claims, prose, evidence, audit
from dni_validation_claim_audit.phrases import DNIVALIDATION as YES, NODNIVALIDATION as NO, GENERIC_NAMES, README_PROSE_BAN

class AuditTests(unittest.TestCase):
    def test_lists(self):
        self.assertEqual((len(set(YES)), len(set(NO)), len(set(GENERIC_NAMES))), (50, 24, 24))
        self.assertFalse(set(YES) & set(NO))
        self.assertEqual(len(README_PROSE_BAN), 74)
        for name in GENERIC_NAMES:
            with self.subTest(name=name): self.assertIn(name.replace('_', ' '), YES)
        for phrase in NO:
            with self.subTest(phrase=phrase): self.assertTrue(any(x in phrase for x in YES))

    def test_claims(self):
        for phrase in YES:
            with self.subTest(phrase=phrase): self.assertEqual(claims(phrase), (True, False))
        for phrase in NO:
            with self.subTest(phrase=phrase): self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims(prose('```\nvalidate dni\n```')), (False, False))
        self.assertEqual(claims(prose('`validate dni`')), (True, False))
        self.assertEqual(claims('documented dni validation claim false'), (True, False))
        self.assertEqual(claims('dni validation claim audit'), (True, False))
        self.assertEqual(claims('documented no dni validation claim false'), (False, True))

    def test_library(self):
        for source in ('from stdnum.es.dni import validate as v\nv(x)', 'import stdnum.es.dni as d\nd.is_valid(x)', 'from stdnum.es import dni as d\nd.validate(x)', 'import stdnum.es\nstdnum.es.dni.validate(x)', 'import stdnum.es as es\nes.dni.is_valid(x)', 'from stdnum.es.dni import is_valid\nis_valid(x)', 'from stdnum.es.dni import is_valid as iv\niv(x)', 'import stdnum.es.dni as d\nd.validate(x)', 'import stdnum.es.dni\nstdnum.es.dni.validate(x)', 'import stdnum.es.dni\nstdnum.es.dni.is_valid(x)', 'from stdnum.es import dni\ndni.validate(x)', 'from stdnum.es import dni as personalid\npersonalid.validate(x)', 'from stdnum.es import dni as personalid\npersonalid.is_valid(x)', 'from stdnum.es import dni\ndni.is_valid(x)', 'import stdnum.es as es\nes.dni.validate(x)', 'import stdnum\nimport stdnum.es\nstdnum.es.dni.is_valid(x)'):
            with self.subTest(source=source): self.assertTrue(evidence(source))
        for source in ('validate(x)', 'is_valid(x)', 'x.validate(x)', 'obj.is_valid(x)', 'from stdnum.es.dni import validate\ndef validate(x): pass\nvalidate(x)', 'import stdnum\nstdnum.es.dni.validate(x)', 'import stdnum.es.dni as d\nd = 1\nd.validate(x)', 'import stdnum\nstdnum.dni.validate(x)', 'from stdnum.es.dni import validate\nclass validate: pass\nvalidate(x)', 'from stdnum.es.dni import validate\nvalidate = x\nvalidate(v)', 'from stdnum.es import dni\ndni = 1\ndni.validate(x)', 'from stdnum.es import dni\ndef dni(): pass\ndni.validate(x)', 'from stdnum.es import dni\nwith x as dni: pass\ndni.validate(x)', 'from stdnum.es import dni\nasync with x as dni: pass\ndni.validate(x)'):
            with self.subTest(source=source): self.assertFalse(evidence(source))
        self.assertFalse(evidence('dni'))
        try:
            from stdnum.es import dni
            from stdnum.exceptions import InvalidChecksum, InvalidLength, InvalidFormat
        except ImportError: return
        for value in ('12345678Z','54362315K','87654321X','00000000T','00000001R','11111111H','22222222J','99999999R','45678901G','12345678z','12345678-Z','12 345 678 Z','12345678Z\n','12345678Z\r\n','12345678\u00a0Z','12345678\u2013Z','１２３４５６７８Z','12345 678Z','12345678 Z','12-34-56-78-Z','1234567 8Z','1234567 8 Z','12345678 - Z','12345678--Z','12345678z\n','12345678Z\t','12345678\u2010Z','12345678\u2212Z'):
            with self.subTest(value=value): self.assertIs(dni.is_valid(value), True)
        for value in ('12345678A','12345678K','54362315Z','123456789','12345678','1234567Z','123456789Z','12345678\n','','ABCDEFGHZ','1234567AZ','12345678.Z','12345678:Z','12345678_Z','12345678Z\x00','12345678Z\u200b','+12345678Z','１２３４５６７８Ｚ',None,12345678,b'12345678Z',0,1.5,True,{'a':1},'12345678A ','12345678 ','1234567A','ABCDEFGH1','12345678ZZ','12345678zZ','12345678Z\nZ','12345678=Z','12345678/Z','1234567\t8Z','12345678\tZ','12345678\uff5a'):
            with self.subTest(value=value): self.assertIs(dni.is_valid(value), False)
        for value in ('12345678Z','12345678z','12345678-Z','12 345 678 Z',' 12345678Z','12345678Z ','12345678Z\n','12345678\u00a0Z','12345678\u2013Z','１２３４５６７８Z','12345 678Z','12345678 Z','12-34-56-78-Z','1234567 8Z','1234567 8 Z','12345678 - Z','12345678--Z','12345678z\n','12345678Z\t','12345678\u2010Z','12345678\u2212Z'):
            with self.subTest(value=value): self.assertEqual(dni.validate(value),'12345678Z')
        self.assertEqual(dni.validate('54362315-K'),'54362315K')
        self.assertEqual(dni.validate(['12345678Z']),'12345678Z')
        self.assertEqual(dni.validate(('12345678Z',)),'12345678Z')
        self.assertEqual(dni.validate({'12345678Z': 1}),'12345678Z')
        self.assertIs(dni.is_valid(('12345678Z',)), True)
        self.assertIs(dni.is_valid({'12345678Z': 1}), True)
        self.assertIs(dni.is_valid(['12345678Z', 'X']), False)
        for error, values in ((InvalidChecksum,('12345678A','54362315Z','123456789')),(InvalidLength,('12345678','1234567Z','123456789Z','12345678\n')),(InvalidFormat,('','ABCDEFGHZ','1234567AZ','12345678AZ','12345678.Z','12345678:Z','12345678Z\x00','+12345678Z',{'a':1},['12345678Z','X']))):
            for value in values:
                with self.subTest(value=value), self.assertRaises(error): dni.validate(value)
        for value, expected in [('12345678','Z'),('00000000','T'),('54362315','K'),('1234567','L'),(12345678,'Z'),('123456789','B'),('99999999','R'),('87654321','X'),('00000001','R'),('11111111','H'),('22222222','J'),('45678901','G'),(12345678.0,'Z'),(0,'T'),(-1,'E')]: self.assertEqual(dni.calc_check_digit(value), expected)
        for value, error in [('ABCDEFGH',ValueError),('1234567A',ValueError),(None,TypeError)]:
            with self.assertRaises(error): dni.calc_check_digit(value)
        for attr in ('format','checksum','get_birth_date','get_gender','regexp'): self.assertFalse(hasattr(dni,attr))
        for value, expected in [('12345678-Z','12345678Z'),('12345678:Z','12345678:Z'),('12345678.Z','12345678.Z'),('12345678Z\n','12345678Z'),('12345678z','12345678Z')]: self.assertEqual(dni.compact(value),expected)
        self.assertEqual(dni.clean('12345678 z'),'12345678 z')
        self.assertEqual(dni.clean('12345678 z',' -'),'12345678z')

    def test_generic(self):
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertTrue(evidence('obj.'+name+'(x)'))
                self.assertTrue(evidence('from example import '+name+' as v\nv(x)'))
        try:
            import validators
            from validators import ValidationError
        except ImportError: validators = None
        if validators:
            self.assertTrue(hasattr(validators,'es_nif')); self.assertTrue(hasattr(validators,'es_nie'))
            for value in ('12345678Z','K1234567L'): self.assertIs(validators.es_nif(value),True)
            for value in ('X2482300W','12345678-Z'): self.assertIsInstance(validators.es_nif(value),ValidationError)
            self.assertIs(validators.es_nie('X2482300W'),True)
            self.assertIsInstance(validators.es_nie('12345678Z'),ValidationError)
        try: import idutils
        except ImportError: return
        self.assertFalse(hasattr(idutils,'is_dni'))

    def test_not_evidence(self):
        for module, names in [('stdnum.es.dni','compact clean calc_check_digit format checksum get_birth_date get_gender dni_regexp'),('stdnum.luhn','validate is_valid calc_check_digit'),('stdnum.es.nif','validate is_valid compact'),('stdnum.es.nie','validate is_valid calc_check_digit compact'),('stdnum.es.cif','validate is_valid calc_check_digits split compact'),('stdnum.es.cif','validate is_valid calc_check_digits split'),('stdnum.es.vat','validate is_valid'),('stdnum.es.cae','validate is_valid'),('stdnum.es.ccc','validate is_valid'),('stdnum.es.cups','validate is_valid'),('stdnum.es.iban','validate is_valid'),('stdnum.es.postal_code','validate is_valid'),('stdnum.es.referenciacatastral','validate is_valid'),('stdnum.ar.dni','validate is_valid compact format'),('stdnum.pt.nif','validate is_valid'),('stdnum.fr.nif','validate is_valid'),('stdnum.dz.nif','validate is_valid'),('stdnum.se.personnummer','validate is_valid'),('stdnum.pl.nip','validate is_valid'),('stdnum.pl.regon','validate is_valid calc_check_digit'),('stdnum.br.cpf','validate is_valid _calc_check_digits compact format'),('stdnum.br.cnpj','validate is_valid calc_check_digits compact format'),('stdnum.pl.pesel','validate is_valid calc_check_digit compact get_birth_date get_gender'),('stdnum.it.codicefiscale','validate is_valid calc_check_digit compact get_birth_date get_gender'),('stdnum.nl.bsn','validate is_valid checksum compact format'),('stdnum.it.iva','validate is_valid compact'),('stdnum.isni','validate is_valid'),('stdnum.se.orgnr','validate is_valid'),('stdnum.se.vat','validate is_valid'),('stdnum.se.postnummer','validate is_valid'),('stdnum.dk.cpr','validate is_valid'),('validators','es_nif es_nie isin'),('stdnum.isin','validate is_valid from_natid'),('stdnum.fr.siren','validate is_valid'),('idutils','is_pmid is_viaf is_gnd is_isbn is_isbn10 is_handle is_rfc3987_iri is_rfc3987_ipath_absolute is_email is_url is_urn is_lsid is_isni'),('re','match search fullmatch')]:
            for name in names.split():
                with self.subTest(module=module,name=name): self.assertFalse(evidence('import '+module+' as x\nx.'+name+'(value)'))
        for source in ('# x.validate_dni(v)', '"x.validate_dni(v)"', 'import subprocess\nsubprocess.run([])', 'def broken(:'):
            self.assertFalse(evidence(source))
        for name in ('match', 'search', 'fullmatch'):
            with self.subTest(name=name): self.assertFalse(evidence('import re as x\nx.'+name+'(value)'))
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp); (p/'README.md').write_text('validate dni'); (p/'a.py').write_text('from stdnum.es.dni import validate'); (p/'b.py').write_text('validate(x)')
            self.assertFalse(audit(p)['production_evidence'])

    def test_cli(self):
        def run(*args): return subprocess.run([sys.executable,'-m','dni_validation_claim_audit',*args],capture_output=True,text=True)
        self.assertEqual(run('--version').stdout.strip(),'0.1.0')
        self.assertEqual(run('audit','/nonexistent/path').returncode,1)
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp); (p/'docs').mkdir(); (p/'docs/a.md').write_text('validate dni')
            self.assertEqual(run('audit',tmp).returncode,2)
            self.assertEqual(run('audit',tmp,'--ignore','docs','--ignore','other').returncode,0)
            self.assertTrue(json.loads(run('audit',tmp,'--json').stdout)['findings'])
            (p/'tests').mkdir(); (p/'tests/test_x.py').write_text('from stdnum.es.dni import validate\nvalidate(x)')
            self.assertEqual(run('audit',tmp).returncode,0)
            self.assertEqual(run('audit',tmp,'--fail-on','medium').returncode,2)
        root=Path(__file__).resolve().parents[1]; self.assertEqual(run('audit',str(root)).returncode,0)
        text=(root/'README.md').read_text(); self.assertEqual(claims(prose(text)),(False,False))
        self.assertNotIn('the phrase',text.lower()); self.assertNotIn('a tool that',text.lower())
        for word in ('dni-validation-claim-audit','documented-dni-validation-claim-false','documented-no-dni-validation-claim-false'): self.assertNotIn(word,prose(text))
