# مكتبة pydifact للغة APL

مكتبة pydifact للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pydifact`.

## التثبيت

```
عمار مكتبة تحميل pydifact
```

أو من داخل مشروعك:

```apl
استورد pydifact
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pydifact`، فلازم تكون متسطبة:

```
pip install pydifact
```

## الكلمات اللي بتضيفها

**166 عنصراً عربياً** (الدوال: 144، الثوابت: 22).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيديفاكت_بارسير_بارسير` | `pydifact.parser.Parser` | دالة |
| `بيديفاكت_بارسير_بارسير_بارس` | `pydifact.parser.Parser.parse` | دالة |
| `بيديفاكت_بارسير_بارسير_جلب_كونترول_تشاراكتيرس` | `pydifact.parser.Parser.get_control_characters` | دالة |
| `بيديفاكت_بارسير_بارسير_كونفيرت_توكينس_إلى_راو_سيجمينتس` | `pydifact.parser.Parser.convert_tokens_to_raw_segments` | دالة |
| `بيديفاكت_بارسير_بارسير_كونفيرت_راو_سيجمينت_إلى_سيجمينت` | `pydifact.parser.Parser.convert_raw_segment_to_segment` | دالة |
| `بيديفاكت_بارسير_توكين_مكرر` | `pydifact.parser.TokenIterator` | دالة |
| `بيديفاكت_بارسير_توكين_مكرر_بوش_باك` | `pydifact.parser.TokenIterator.push_back` | دالة |
| `بيديفاكت_توكين_توكين` | `pydifact.token.Token` | دالة |
| `بيديفاكت_توكينيزير_توكينيزير` | `pydifact.tokenizer.Tokenizer` | دالة |
| `بيديفاكت_توكينيزير_توكينيزير_اقرأ_التالي_حرف` | `pydifact.tokenizer.Tokenizer.read_next_char` | دالة |
| `بيديفاكت_توكينيزير_توكينيزير_جلب_التالي_توكين` | `pydifact.tokenizer.Tokenizer.get_next_token` | دالة |
| `بيديفاكت_توكينيزير_توكينيزير_جلب_التالي_حرف` | `pydifact.tokenizer.Tokenizer.get_next_char` | دالة |
| `بيديفاكت_توكينيزير_توكينيزير_جلب_توكينس` | `pydifact.tokenizer.Tokenizer.get_tokens` | دالة |
| `بيديفاكت_توكينيزير_توكينيزير_ستور_كورينت_حرف_اند_اقرأ_التالي` | `pydifact.tokenizer.Tokenizer.store_current_char_and_read_next` | دالة |
| `بيديفاكت_توكينيزير_توكينيزير_نهاية_من_ميساج` | `pydifact.tokenizer.Tokenizer.end_of_message` | دالة |
| `بيديفاكت_توكينيزير_توكينيزير_هل_كونترول_تشاراكتير` | `pydifact.tokenizer.Tokenizer.is_control_character` | دالة |
| `بيديفاكت_توكينيزير_توكينيزير_يكستراكت_ستوريد_تشارس` | `pydifact.tokenizer.Tokenizer.extract_stored_chars` | دالة |
| `بيديفاكت_سيجمينتس_سيجمينت` | `pydifact.segments.Segment` | دالة |
| `بيديفاكت_سيجمينتس_سيجمينت_فاكتوري` | `pydifact.segments.SegmentFactory` | دالة |
| `بيديفاكت_سيجمينتس_سيجمينت_فاكتوري_إنشاء_سيجمينت` | `pydifact.segments.SegmentFactory.create_segment` | دالة |
| `بيديفاكت_سيجمينتس_سيجمينت_فاليدات` | `pydifact.segments.Segment.validate` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_راو_سيجمينت_كوليكتيون` | `pydifact.segmentcollection.RawSegmentCollection` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_راو_سيجمينت_كوليكتيون_جلب_فوتير_سيجمينت` | `pydifact.segmentcollection.RawSegmentCollection.get_footer_segment` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_راو_سيجمينت_كوليكتيون_جلب_هيدير_سيجمينت` | `pydifact.segmentcollection.RawSegmentCollection.get_header_segment` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_راو_سيجمينت_كوليكتيون_فاليدات` | `pydifact.segmentcollection.RawSegmentCollection.validate` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير` | `pydifact.segmentcollection.AbstractSegmentsContainer` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_أضف_سيجمينت` | `pydifact.segmentcollection.AbstractSegmentsContainer.add_segment` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_أضف_سيجمينتس` | `pydifact.segmentcollection.AbstractSegmentsContainer.add_segments` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_جلب_سيجمينت` | `pydifact.segmentcollection.AbstractSegmentsContainer.get_segment` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_جلب_سيجمينتس` | `pydifact.segmentcollection.AbstractSegmentsContainer.get_segments` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_جلب_فوتير_سيجمينت` | `pydifact.segmentcollection.AbstractSegmentsContainer.get_footer_segment` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_جلب_هيدير_سيجمينت` | `pydifact.segmentcollection.AbstractSegmentsContainer.get_header_segment` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_سيرياليز` | `pydifact.segmentcollection.AbstractSegmentsContainer.serialize` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_فاليدات` | `pydifact.segmentcollection.AbstractSegmentsContainer.validate` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_فروم_سيجمينتس` | `pydifact.segmentcollection.AbstractSegmentsContainer.from_segments` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_فروم_نص` | `pydifact.segmentcollection.AbstractSegmentsContainer.from_str` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_قسّم_حسب` | `pydifact.segmentcollection.AbstractSegmentsContainer.split_by` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_ميساج` | `pydifact.segmentcollection.Message` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_ميساج_جلب_فوتير_سيجمينت` | `pydifact.segmentcollection.Message.get_footer_segment` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_ميساج_جلب_هيدير_سيجمينت` | `pydifact.segmentcollection.Message.get_header_segment` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_ميساج_فاليدات` | `pydifact.segmentcollection.Message.validate` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج` | `pydifact.segmentcollection.Interchange` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_أضف_سيجمينت` | `pydifact.segmentcollection.Interchange.add_segment` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_أضف_ميساج` | `pydifact.segmentcollection.Interchange.add_message` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_جلب_فوتير_سيجمينت` | `pydifact.segmentcollection.Interchange.get_footer_segment` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_جلب_ميساجيس` | `pydifact.segmentcollection.Interchange.get_messages` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_جلب_هيدير_سيجمينت` | `pydifact.segmentcollection.Interchange.get_header_segment` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_فاليدات` | `pydifact.segmentcollection.Interchange.validate` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_فروم_سيجمينتس` | `pydifact.segmentcollection.Interchange.from_segments` | دالة |
| `بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_فروم_ملف` | `pydifact.segmentcollection.Interchange.from_file` | دالة |
| `بيديفاكت_سيرياليزير_سيرياليزير` | `pydifact.serializer.Serializer` | دالة |
| `بيديفاكت_سيرياليزير_سيرياليزير_سيرياليز` | `pydifact.serializer.Serializer.serialize` | دالة |
| `بيديفاكت_سيرياليزير_سيرياليزير_يسكاب` | `pydifact.serializer.Serializer.escape` | دالة |
| `بيديفاكت_سينتاكس_ف_1_C_تاريخ_اند_وقت_من_بريباراتيون` | `pydifact.syntax.v1.CDateAndTimeOfPreparation` | دالة |
| `بيديفاكت_سينتاكس_ف_1_C_ريسيبينتس_ريفيرينك` | `pydifact.syntax.v1.CRecipientsReference` | دالة |
| `بيديفاكت_سينتاكس_ف_1_C_سينتاكس_يدينتيفير` | `pydifact.syntax.v1.CSyntaxIdentifier` | دالة |
| `بيديفاكت_سينتاكس_ف_1_C_ينتيرتشانج_ريسيبينت` | `pydifact.syntax.v1.CInterchangeRecipient` | دالة |
| `بيديفاكت_سينتاكس_ف_1_C_ينتيرتشانج_سيندير` | `pydifact.syntax.v1.CInterchangeSender` | دالة |
| `بيديفاكت_سينتاكس_ف_1_UNA_سيجمينت` | `pydifact.syntax.v1.UNASegment` | دالة |
| `بيديفاكت_سينتاكس_ف_1_UNA_سيجمينت_فاليدات` | `pydifact.syntax.v1.UNASegment.validate` | دالة |
| `بيديفاكت_سينتاكس_ف_1_UNB_سيجمينت` | `pydifact.syntax.v1.UNBSegment` | دالة |
| `بيديفاكت_سينتاكس_ف_1_ابليكاتيون_ريفيرينك` | `pydifact.syntax.v1.ApplicationReference` | دالة |
| `بيديفاكت_سينتاكس_ف_1_ادريس_فور_اعكس_راوتينج` | `pydifact.syntax.v1.AddressForReverseRouting` | دالة |
| `بيديفاكت_سينتاكس_ف_1_اسم_اند_ادريس_سطر` | `pydifact.syntax.v1.NameAndAddressLine` | دالة |
| `بيديفاكت_سينتاكس_ف_1_اكنوليدجيمينت_ريكويست` | `pydifact.syntax.v1.AcknowledgementRequest` | دالة |
| `بيديفاكت_سينتاكس_ف_1_بارتي_اسم` | `pydifact.syntax.v1.PartyName` | دالة |
| `بيديفاكت_سينتاكس_ف_1_بارتي_اسم_فورمات` | `pydifact.syntax.v1.PartyNameFormat` | دالة |
| `بيديفاكت_سينتاكس_ف_1_بارتي_اسم_كومبوسيت` | `pydifact.syntax.v1.PartyNameComposite` | دالة |
| `بيديفاكت_سينتاكس_ف_1_بارتي_يدينتيفيكاتيون_ديتيلس` | `pydifact.syntax.v1.PartyIdentificationDetails` | دالة |
| `بيديفاكت_سينتاكس_ف_1_بروسيسينج_بريوريتي_كود` | `pydifact.syntax.v1.ProcessingPriorityCode` | دالة |
| `بيديفاكت_سينتاكس_ف_1_تاريخ` | `pydifact.syntax.v1.Date` | دالة |
| `بيديفاكت_سينتاكس_ف_1_تيست_ينديكاتور` | `pydifact.syntax.v1.TestIndicator` | دالة |
| `بيديفاكت_سينتاكس_ف_1_راوتينج_ادريس` | `pydifact.syntax.v1.RoutingAddress` | دالة |
| `بيديفاكت_سينتاكس_ف_1_ريسيبينت_ريفيرينك_باسورد` | `pydifact.syntax.v1.RecipientReferencePassword` | دالة |
| `بيديفاكت_سينتاكس_ف_1_ريسيبينت_ريفيرينك_باسورد_كواليفير` | `pydifact.syntax.v1.RecipientReferencePasswordQualifier` | دالة |
| `بيديفاكت_سينتاكس_ف_1_ريسيبينت_يدينتيفيكاتيون` | `pydifact.syntax.v1.RecipientIdentification` | دالة |
| `بيديفاكت_سينتاكس_ف_1_سيرفيك_نص_ادفيك` | `pydifact.syntax.v1.ServiceStringAdvice` | دالة |
| `بيديفاكت_سينتاكس_ف_1_سينتاكس_يدينتيفير` | `pydifact.syntax.v1.SyntaxIdentifier` | دالة |
| `بيديفاكت_سينتاكس_ف_1_سيندير_يدينتيفيكاتيون` | `pydifact.syntax.v1.SenderIdentification` | دالة |
| `بيديفاكت_سينتاكس_ف_1_كومونيكاتيون_اجريمينت_ID` | `pydifact.syntax.v1.CommunicationAgreementID` | دالة |
| `بيديفاكت_سينتاكس_ف_1_وقت` | `pydifact.syntax.v1.Time` | دالة |
| `بيديفاكت_سينتاكس_ف_1_يدينتيفيكاتيون_كود_كواليفير` | `pydifact.syntax.v1.IdentificationCodeQualifier` | دالة |
| `بيديفاكت_سينتاكس_ف_1_ينتيرتشانج_كونترول_ريفيرينك` | `pydifact.syntax.v1.InterchangeControlReference` | دالة |
| `بيديفاكت_سينتاكس_ف_2_UNA_سيجمينت` | `pydifact.syntax.v2.UNASegment` | دالة |
| `بيديفاكت_سينتاكس_ف_3_UNA_سيجمينت` | `pydifact.syntax.v3.UNASegment` | دالة |
| `بيديفاكت_سينتاكس_ف_3_UNB_سيجمينت` | `pydifact.syntax.v3.UNBSegment` | دالة |
| `بيديفاكت_سينتاكس_ف_4_C_تاريخ_اند_وقت_من_بريباراتيون` | `pydifact.syntax.v4.CDateAndTimeOfPreparation` | دالة |
| `بيديفاكت_سينتاكس_ف_4_C_ريسيبينت_ريفيرينك_باسورد` | `pydifact.syntax.v4.CRecipientReferencePassword` | دالة |
| `بيديفاكت_سينتاكس_ف_4_C_سينتاكس_يدينتيفير` | `pydifact.syntax.v4.CSyntaxIdentifier` | دالة |
| `بيديفاكت_سينتاكس_ف_4_C_ينتيرتشانج_ريسيبينت` | `pydifact.syntax.v4.CInterchangeRecipient` | دالة |
| `بيديفاكت_سينتاكس_ف_4_C_ينتيرتشانج_سيندير` | `pydifact.syntax.v4.CInterchangeSender` | دالة |
| `بيديفاكت_سينتاكس_ف_4_UNA_سيجمينت` | `pydifact.syntax.v4.UNASegment` | دالة |
| `بيديفاكت_سينتاكس_ف_4_UNB_سيجمينت` | `pydifact.syntax.v4.UNBSegment` | دالة |
| `بيديفاكت_سينتاكس_ف_4_أول_اند_آخر_ترانسفير` | `pydifact.syntax.v4.FirstAndLastTransfer` | دالة |
| `بيديفاكت_سينتاكس_ف_4_اكتيون` | `pydifact.syntax.v4.Action` | دالة |
| `بيديفاكت_سينتاكس_ف_4_اكنوليدجيمينت_ريكويست` | `pydifact.syntax.v4.AcknowledgementRequest` | دالة |
| `بيديفاكت_سينتاكس_ف_4_بروسيسينج_بريوريتي_كود` | `pydifact.syntax.v4.ProcessingPriorityCode` | دالة |
| `بيديفاكت_سينتاكس_ف_4_ترانسفير_بوسيتيون` | `pydifact.syntax.v4.TransferPosition` | دالة |
| `بيديفاكت_سينتاكس_ف_4_تشاراكتير_ينكودينج` | `pydifact.syntax.v4.CharacterEncoding` | دالة |
| `بيديفاكت_سينتاكس_ف_4_تيست_ينديكاتور` | `pydifact.syntax.v4.TestIndicator` | دالة |
| `بيديفاكت_سينتاكس_ف_4_دوبليكات_ينديكاتور` | `pydifact.syntax.v4.DuplicateIndicator` | دالة |
| `بيديفاكت_سينتاكس_ف_4_سيرفيك_سيجمينت_تاج` | `pydifact.syntax.v4.ServiceSegmentTag` | دالة |
| `بيديفاكت_سينتاكس_ف_4_سيرفيك_كود_قائمة_ديريكتوري_فيرسيون_رقم` | `pydifact.syntax.v4.ServiceCodeListDirectoryVersionNumber` | دالة |
| `بيديفاكت_سينتاكس_ف_4_سيكتيون_يدينتيفيكاتيون` | `pydifact.syntax.v4.SectionIdentification` | دالة |
| `بيديفاكت_سينتاكس_ف_4_سينتاكس_خطأ` | `pydifact.syntax.v4.SyntaxError` | دالة |
| `بيديفاكت_سينتاكس_ف_4_سينتاكس_يدينتيفير` | `pydifact.syntax.v4.SyntaxIdentifier` | دالة |
| `بيديفاكت_سينتاكس_ف_4_كونترولينج_اجينسي` | `pydifact.syntax.v4.ControllingAgency` | دالة |
| `بيديفاكت_سينتاكس_ف_4_ميساج_اوثينتيكاتيون_كود` | `pydifact.syntax.v4.MessageAuthenticationCode` | دالة |
| `بيديفاكت_سينتاكس_ف_4_ميساج_اوثينتيكاتيون_كود_كواليفير` | `pydifact.syntax.v4.MessageAuthenticationCodeQualifier` | دالة |
| `بيديفاكت_سينتاكس_ف_4_ميساج_ريليس_رقم` | `pydifact.syntax.v4.MessageReleaseNumber` | دالة |
| `بيديفاكت_سينتاكس_ف_4_ميساج_فيرسيون_رقم` | `pydifact.syntax.v4.MessageVersionNumber` | دالة |
| `بيديفاكت_سينتاكس_ف_4_ميساج_نوع` | `pydifact.syntax.v4.MessageType` | دالة |
| `بيديفاكت_سينتاكس_ف_4_ميساج_نوع_سوب_فونكتيون_يدينتيفيكاتيون` | `pydifact.syntax.v4.MessageTypeSubFunctionIdentification` | دالة |
| `بيديفاكت_سينتاكس_ف_4_يدينتيفيكاتيون_كود_كواليفير` | `pydifact.syntax.v4.IdentificationCodeQualifier` | دالة |
| `بيديفاكت_سينتاكس_ف_4_ينتيرتشانج_اجريمينت_يدينتيفير` | `pydifact.syntax.v4.InterchangeAgreementIdentifier` | دالة |
| `بيديفاكت_سينتاكس_ف_4_ينتيرتشانج_ريسيبينت_يدينتيفيكاتيون` | `pydifact.syntax.v4.InterchangeRecipientIdentification` | دالة |
| `بيديفاكت_سينتاكس_ف_4_ينتيرتشانج_ريسيبينت_ينتيرنال_سوب_يدينتيفيكاتيون` | `pydifact.syntax.v4.InterchangeRecipientInternalSubIdentification` | دالة |
| `بيديفاكت_سينتاكس_ف_4_ينتيرتشانج_ريسيبينت_ينتيرنال_يدينتيفيكاتيون` | `pydifact.syntax.v4.InterchangeRecipientInternalIdentification` | دالة |
| `بيديفاكت_سينتاكس_ف_4_ينتيرتشانج_سيندير_ينتيرنال_سوب_يدينتيفيكاتيون` | `pydifact.syntax.v4.InterchangeSenderInternalSubIdentification` | دالة |
| `بيديفاكت_سينتاكس_ف_4_ينتيرتشانج_سيندير_ينتيرنال_يدينتيفيكاتيون` | `pydifact.syntax.v4.InterchangeSenderInternalIdentification` | دالة |
| `بيديفاكت_سينتاكس_ف_4_ينتيرتشانج_كونترول_ريفيرينك` | `pydifact.syntax.v4.InterchangeControlReference` | دالة |
| `بيديفاكت_سينتاكس_كومون_اسيرت_ا` | `pydifact.syntax.common.assert_a` | دالة |
| `بيديفاكت_سينتاكس_كومون_اسيرت_ا_أقصى` | `pydifact.syntax.common.assert_a_max` | دالة |
| `بيديفاكت_سينتاكس_كومون_اسيرت_ان` | `pydifact.syntax.common.assert_an` | دالة |
| `بيديفاكت_سينتاكس_كومون_اسيرت_ان_أقصى` | `pydifact.syntax.common.assert_an_max` | دالة |
| `بيديفاكت_سينتاكس_كومون_اسيرت_فورمات` | `pydifact.syntax.common.assert_format` | دالة |
| `بيديفاكت_سينتاكس_كومون_اسيرت_ن` | `pydifact.syntax.common.assert_n` | دالة |
| `بيديفاكت_سينتاكس_كومون_اسيرت_ن_أقصى` | `pydifact.syntax.common.assert_n_max` | دالة |
| `بيديفاكت_سينتاكس_كومون_بيانات_يليمينت` | `pydifact.syntax.common.DataElement` | دالة |
| `بيديفاكت_سينتاكس_كومون_بيانات_يليمينت_فاكتوري` | `pydifact.syntax.common.DataElementFactory` | دالة |
| `بيديفاكت_سينتاكس_كومون_بيانات_يليمينت_فاكتوري_إنشاء_بيانات_يليمينت` | `pydifact.syntax.common.DataElementFactory.create_data_element` | دالة |
| `بيديفاكت_سينتاكس_كومون_بيانات_يليمينت_فاليدات` | `pydifact.syntax.common.DataElement.validate` | دالة |
| `بيديفاكت_سينتاكس_كومون_سينتاكس_فيرسيون_رقم` | `pydifact.syntax.common.SyntaxVersionNumber` | دالة |
| `بيديفاكت_سينتاكس_كومون_كود` | `pydifact.syntax.common.Code` | دالة |
| `بيديفاكت_سينتاكس_كومون_كومبوسيت_بيانات_يليمينت` | `pydifact.syntax.common.CompositeDataElement` | دالة |
| `بيديفاكت_سينتاكس_كومون_كومبوسيت_بيانات_يليمينت_فاليدات` | `pydifact.syntax.common.CompositeDataElement.validate` | دالة |
| `بيديفاكت_سينتاكس_كومون_هل_يديفاكت_الفانوم` | `pydifact.syntax.common.is_edifact_alphanum` | دالة |
| `بيديفاكت_كونترول_تشاراكتيرس_تشاراكتيرس` | `pydifact.control.characters.Characters` | دالة |
| `بيديفاكت_كونترول_تشاراكتيرس_تشاراكتيرس_فروم_نص` | `pydifact.control.characters.Characters.from_str` | دالة |
| `بيديفاكت_كونترول_تشاراكتيرس_تشاراكتيرس_ويث_كونترول_تشاراكتير` | `pydifact.control.characters.Characters.with_control_character` | دالة |
| `بيديفاكت_وتيلس_جلب_سينتاكس_ريليس_فيرسيون` | `pydifact.utils.get_syntax_release_version` | دالة |
| `بيديفاكت_يكسيبتيونس_EDI_سينتاكس_خطأ` | `pydifact.exceptions.EDISyntaxError` | دالة |
| `بيديفاكت_يكسيبتيونس_فاليداتيون_خطأ` | `pydifact.exceptions.ValidationError` | دالة |
| `بيديفاكت_يكسيبتيونس_ميسينج_يمبليمينتاتيون_وارنينج` | `pydifact.exceptions.MissingImplementationWarning` | دالة |
| `بيديفاكت_بارسير_EDI_افتراضي_ديريكتوري` | `pydifact.parser.EDI_DEFAULT_DIRECTORY` | ثابت |
| `بيديفاكت_بارسير_EDI_افتراضي_سينتاكس` | `pydifact.parser.EDI_DEFAULT_SYNTAX` | ثابت |
| `بيديفاكت_بارسير_EDI_افتراضي_فيرسيون` | `pydifact.parser.EDI_DEFAULT_VERSION` | ثابت |
| `بيديفاكت_سيجمينتس_EDI_افتراضي_ديريكتوري` | `pydifact.segments.EDI_DEFAULT_DIRECTORY` | ثابت |
| `بيديفاكت_سيجمينتس_EDI_افتراضي_سينتاكس` | `pydifact.segments.EDI_DEFAULT_SYNTAX` | ثابت |
| `بيديفاكت_سيجمينتس_EDI_افتراضي_فيرسيون` | `pydifact.segments.EDI_DEFAULT_VERSION` | ثابت |
| `بيديفاكت_سيجمينتس_M` | `pydifact.segments.M` | ثابت |
| `بيديفاكت_سيجمينتكوليكتيون_ميساج_فوتير_TAG` | `pydifact.segmentcollection.Message.FOOTER_TAG` | ثابت |
| `بيديفاكت_سيجمينتكوليكتيون_ميساج_هيدير_TAG` | `pydifact.segmentcollection.Message.HEADER_TAG` | ثابت |
| `بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_فوتير_TAG` | `pydifact.segmentcollection.Interchange.FOOTER_TAG` | ثابت |
| `بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_هيدير_TAG` | `pydifact.segmentcollection.Interchange.HEADER_TAG` | ثابت |
| `بيديفاكت_سينتاكس_ف_1_C` | `pydifact.syntax.v1.C` | ثابت |
| `بيديفاكت_سينتاكس_ف_1_M` | `pydifact.syntax.v1.M` | ثابت |
| `بيديفاكت_سينتاكس_ف_4_C` | `pydifact.syntax.v4.C` | ثابت |
| `بيديفاكت_سينتاكس_ف_4_M` | `pydifact.syntax.v4.M` | ثابت |
| `بيديفاكت_سينتاكس_كومون_EDI_افتراضي_فيرسيون` | `pydifact.syntax.common.EDI_DEFAULT_VERSION` | ثابت |
| `بيديفاكت_سينتاكس_كومون_M` | `pydifact.syntax.common.M` | ثابت |
| `بيديفاكت_كونستانتس_C` | `pydifact.constants.C` | ثابت |
| `بيديفاكت_كونستانتس_EDI_افتراضي_ديريكتوري` | `pydifact.constants.EDI_DEFAULT_DIRECTORY` | ثابت |
| `بيديفاكت_كونستانتس_EDI_افتراضي_سينتاكس` | `pydifact.constants.EDI_DEFAULT_SYNTAX` | ثابت |
| `بيديفاكت_كونستانتس_EDI_افتراضي_فيرسيون` | `pydifact.constants.EDI_DEFAULT_VERSION` | ثابت |
| `بيديفاكت_كونستانتس_M` | `pydifact.constants.M` | ثابت |
