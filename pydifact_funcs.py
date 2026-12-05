"""مولّد تلقائياً — مكتبة pydifact لـ APL.

مكتبة pydifact للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydifact، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDIFACT_FUNCS = {
    "بيديفاكت_بارسير_بارسير": "pydifact.parser.Parser",
    "بيديفاكت_بارسير_بارسير_بارس": "pydifact.parser.Parser.parse",
    "بيديفاكت_بارسير_بارسير_جلب_كونترول_تشاراكتيرس": "pydifact.parser.Parser.get_control_characters",
    "بيديفاكت_بارسير_بارسير_كونفيرت_توكينس_إلى_راو_سيجمينتس": "pydifact.parser.Parser.convert_tokens_to_raw_segments",
    "بيديفاكت_بارسير_بارسير_كونفيرت_راو_سيجمينت_إلى_سيجمينت": "pydifact.parser.Parser.convert_raw_segment_to_segment",
    "بيديفاكت_بارسير_توكين_مكرر": "pydifact.parser.TokenIterator",
    "بيديفاكت_بارسير_توكين_مكرر_بوش_باك": "pydifact.parser.TokenIterator.push_back",
    "بيديفاكت_توكين_توكين": "pydifact.token.Token",
    "بيديفاكت_توكينيزير_توكينيزير": "pydifact.tokenizer.Tokenizer",
    "بيديفاكت_توكينيزير_توكينيزير_اقرأ_التالي_حرف": "pydifact.tokenizer.Tokenizer.read_next_char",
    "بيديفاكت_توكينيزير_توكينيزير_جلب_التالي_توكين": "pydifact.tokenizer.Tokenizer.get_next_token",
    "بيديفاكت_توكينيزير_توكينيزير_جلب_التالي_حرف": "pydifact.tokenizer.Tokenizer.get_next_char",
    "بيديفاكت_توكينيزير_توكينيزير_جلب_توكينس": "pydifact.tokenizer.Tokenizer.get_tokens",
    "بيديفاكت_توكينيزير_توكينيزير_ستور_كورينت_حرف_اند_اقرأ_التالي": "pydifact.tokenizer.Tokenizer.store_current_char_and_read_next",
    "بيديفاكت_توكينيزير_توكينيزير_نهاية_من_ميساج": "pydifact.tokenizer.Tokenizer.end_of_message",
    "بيديفاكت_توكينيزير_توكينيزير_هل_كونترول_تشاراكتير": "pydifact.tokenizer.Tokenizer.is_control_character",
    "بيديفاكت_توكينيزير_توكينيزير_يكستراكت_ستوريد_تشارس": "pydifact.tokenizer.Tokenizer.extract_stored_chars",
    "بيديفاكت_سيجمينتس_سيجمينت": "pydifact.segments.Segment",
    "بيديفاكت_سيجمينتس_سيجمينت_فاكتوري": "pydifact.segments.SegmentFactory",
    "بيديفاكت_سيجمينتس_سيجمينت_فاكتوري_إنشاء_سيجمينت": "pydifact.segments.SegmentFactory.create_segment",
    "بيديفاكت_سيجمينتس_سيجمينت_فاليدات": "pydifact.segments.Segment.validate",
    "بيديفاكت_سيجمينتكوليكتيون_راو_سيجمينت_كوليكتيون": "pydifact.segmentcollection.RawSegmentCollection",
    "بيديفاكت_سيجمينتكوليكتيون_راو_سيجمينت_كوليكتيون_جلب_فوتير_سيجمينت": "pydifact.segmentcollection.RawSegmentCollection.get_footer_segment",
    "بيديفاكت_سيجمينتكوليكتيون_راو_سيجمينت_كوليكتيون_جلب_هيدير_سيجمينت": "pydifact.segmentcollection.RawSegmentCollection.get_header_segment",
    "بيديفاكت_سيجمينتكوليكتيون_راو_سيجمينت_كوليكتيون_فاليدات": "pydifact.segmentcollection.RawSegmentCollection.validate",
    "بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير": "pydifact.segmentcollection.AbstractSegmentsContainer",
    "بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_أضف_سيجمينت": "pydifact.segmentcollection.AbstractSegmentsContainer.add_segment",
    "بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_أضف_سيجمينتس": "pydifact.segmentcollection.AbstractSegmentsContainer.add_segments",
    "بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_جلب_سيجمينت": "pydifact.segmentcollection.AbstractSegmentsContainer.get_segment",
    "بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_جلب_سيجمينتس": "pydifact.segmentcollection.AbstractSegmentsContainer.get_segments",
    "بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_جلب_فوتير_سيجمينت": "pydifact.segmentcollection.AbstractSegmentsContainer.get_footer_segment",
    "بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_جلب_هيدير_سيجمينت": "pydifact.segmentcollection.AbstractSegmentsContainer.get_header_segment",
    "بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_سيرياليز": "pydifact.segmentcollection.AbstractSegmentsContainer.serialize",
    "بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_فاليدات": "pydifact.segmentcollection.AbstractSegmentsContainer.validate",
    "بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_فروم_سيجمينتس": "pydifact.segmentcollection.AbstractSegmentsContainer.from_segments",
    "بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_فروم_نص": "pydifact.segmentcollection.AbstractSegmentsContainer.from_str",
    "بيديفاكت_سيجمينتكوليكتيون_مجرد_سيجمينتس_كونتينير_قسّم_حسب": "pydifact.segmentcollection.AbstractSegmentsContainer.split_by",
    "بيديفاكت_سيجمينتكوليكتيون_ميساج": "pydifact.segmentcollection.Message",
    "بيديفاكت_سيجمينتكوليكتيون_ميساج_جلب_فوتير_سيجمينت": "pydifact.segmentcollection.Message.get_footer_segment",
    "بيديفاكت_سيجمينتكوليكتيون_ميساج_جلب_هيدير_سيجمينت": "pydifact.segmentcollection.Message.get_header_segment",
    "بيديفاكت_سيجمينتكوليكتيون_ميساج_فاليدات": "pydifact.segmentcollection.Message.validate",
    "بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج": "pydifact.segmentcollection.Interchange",
    "بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_أضف_سيجمينت": "pydifact.segmentcollection.Interchange.add_segment",
    "بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_أضف_ميساج": "pydifact.segmentcollection.Interchange.add_message",
    "بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_جلب_فوتير_سيجمينت": "pydifact.segmentcollection.Interchange.get_footer_segment",
    "بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_جلب_ميساجيس": "pydifact.segmentcollection.Interchange.get_messages",
    "بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_جلب_هيدير_سيجمينت": "pydifact.segmentcollection.Interchange.get_header_segment",
    "بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_فاليدات": "pydifact.segmentcollection.Interchange.validate",
    "بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_فروم_سيجمينتس": "pydifact.segmentcollection.Interchange.from_segments",
    "بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_فروم_ملف": "pydifact.segmentcollection.Interchange.from_file",
    "بيديفاكت_سيرياليزير_سيرياليزير": "pydifact.serializer.Serializer",
    "بيديفاكت_سيرياليزير_سيرياليزير_سيرياليز": "pydifact.serializer.Serializer.serialize",
    "بيديفاكت_سيرياليزير_سيرياليزير_يسكاب": "pydifact.serializer.Serializer.escape",
    "بيديفاكت_سينتاكس_ف_1_C_تاريخ_اند_وقت_من_بريباراتيون": "pydifact.syntax.v1.CDateAndTimeOfPreparation",
    "بيديفاكت_سينتاكس_ف_1_C_ريسيبينتس_ريفيرينك": "pydifact.syntax.v1.CRecipientsReference",
    "بيديفاكت_سينتاكس_ف_1_C_سينتاكس_يدينتيفير": "pydifact.syntax.v1.CSyntaxIdentifier",
    "بيديفاكت_سينتاكس_ف_1_C_ينتيرتشانج_ريسيبينت": "pydifact.syntax.v1.CInterchangeRecipient",
    "بيديفاكت_سينتاكس_ف_1_C_ينتيرتشانج_سيندير": "pydifact.syntax.v1.CInterchangeSender",
    "بيديفاكت_سينتاكس_ف_1_UNA_سيجمينت": "pydifact.syntax.v1.UNASegment",
    "بيديفاكت_سينتاكس_ف_1_UNA_سيجمينت_فاليدات": "pydifact.syntax.v1.UNASegment.validate",
    "بيديفاكت_سينتاكس_ف_1_UNB_سيجمينت": "pydifact.syntax.v1.UNBSegment",
    "بيديفاكت_سينتاكس_ف_1_ابليكاتيون_ريفيرينك": "pydifact.syntax.v1.ApplicationReference",
    "بيديفاكت_سينتاكس_ف_1_ادريس_فور_اعكس_راوتينج": "pydifact.syntax.v1.AddressForReverseRouting",
    "بيديفاكت_سينتاكس_ف_1_اسم_اند_ادريس_سطر": "pydifact.syntax.v1.NameAndAddressLine",
    "بيديفاكت_سينتاكس_ف_1_اكنوليدجيمينت_ريكويست": "pydifact.syntax.v1.AcknowledgementRequest",
    "بيديفاكت_سينتاكس_ف_1_بارتي_اسم": "pydifact.syntax.v1.PartyName",
    "بيديفاكت_سينتاكس_ف_1_بارتي_اسم_فورمات": "pydifact.syntax.v1.PartyNameFormat",
    "بيديفاكت_سينتاكس_ف_1_بارتي_اسم_كومبوسيت": "pydifact.syntax.v1.PartyNameComposite",
    "بيديفاكت_سينتاكس_ف_1_بارتي_يدينتيفيكاتيون_ديتيلس": "pydifact.syntax.v1.PartyIdentificationDetails",
    "بيديفاكت_سينتاكس_ف_1_بروسيسينج_بريوريتي_كود": "pydifact.syntax.v1.ProcessingPriorityCode",
    "بيديفاكت_سينتاكس_ف_1_تاريخ": "pydifact.syntax.v1.Date",
    "بيديفاكت_سينتاكس_ف_1_تيست_ينديكاتور": "pydifact.syntax.v1.TestIndicator",
    "بيديفاكت_سينتاكس_ف_1_راوتينج_ادريس": "pydifact.syntax.v1.RoutingAddress",
    "بيديفاكت_سينتاكس_ف_1_ريسيبينت_ريفيرينك_باسورد": "pydifact.syntax.v1.RecipientReferencePassword",
    "بيديفاكت_سينتاكس_ف_1_ريسيبينت_ريفيرينك_باسورد_كواليفير": "pydifact.syntax.v1.RecipientReferencePasswordQualifier",
    "بيديفاكت_سينتاكس_ف_1_ريسيبينت_يدينتيفيكاتيون": "pydifact.syntax.v1.RecipientIdentification",
    "بيديفاكت_سينتاكس_ف_1_سيرفيك_نص_ادفيك": "pydifact.syntax.v1.ServiceStringAdvice",
    "بيديفاكت_سينتاكس_ف_1_سينتاكس_يدينتيفير": "pydifact.syntax.v1.SyntaxIdentifier",
    "بيديفاكت_سينتاكس_ف_1_سيندير_يدينتيفيكاتيون": "pydifact.syntax.v1.SenderIdentification",
    "بيديفاكت_سينتاكس_ف_1_كومونيكاتيون_اجريمينت_ID": "pydifact.syntax.v1.CommunicationAgreementID",
    "بيديفاكت_سينتاكس_ف_1_وقت": "pydifact.syntax.v1.Time",
    "بيديفاكت_سينتاكس_ف_1_يدينتيفيكاتيون_كود_كواليفير": "pydifact.syntax.v1.IdentificationCodeQualifier",
    "بيديفاكت_سينتاكس_ف_1_ينتيرتشانج_كونترول_ريفيرينك": "pydifact.syntax.v1.InterchangeControlReference",
    "بيديفاكت_سينتاكس_ف_2_UNA_سيجمينت": "pydifact.syntax.v2.UNASegment",
    "بيديفاكت_سينتاكس_ف_3_UNA_سيجمينت": "pydifact.syntax.v3.UNASegment",
    "بيديفاكت_سينتاكس_ف_3_UNB_سيجمينت": "pydifact.syntax.v3.UNBSegment",
    "بيديفاكت_سينتاكس_ف_4_C_تاريخ_اند_وقت_من_بريباراتيون": "pydifact.syntax.v4.CDateAndTimeOfPreparation",
    "بيديفاكت_سينتاكس_ف_4_C_ريسيبينت_ريفيرينك_باسورد": "pydifact.syntax.v4.CRecipientReferencePassword",
    "بيديفاكت_سينتاكس_ف_4_C_سينتاكس_يدينتيفير": "pydifact.syntax.v4.CSyntaxIdentifier",
    "بيديفاكت_سينتاكس_ف_4_C_ينتيرتشانج_ريسيبينت": "pydifact.syntax.v4.CInterchangeRecipient",
    "بيديفاكت_سينتاكس_ف_4_C_ينتيرتشانج_سيندير": "pydifact.syntax.v4.CInterchangeSender",
    "بيديفاكت_سينتاكس_ف_4_UNA_سيجمينت": "pydifact.syntax.v4.UNASegment",
    "بيديفاكت_سينتاكس_ف_4_UNB_سيجمينت": "pydifact.syntax.v4.UNBSegment",
    "بيديفاكت_سينتاكس_ف_4_أول_اند_آخر_ترانسفير": "pydifact.syntax.v4.FirstAndLastTransfer",
    "بيديفاكت_سينتاكس_ف_4_اكتيون": "pydifact.syntax.v4.Action",
    "بيديفاكت_سينتاكس_ف_4_اكنوليدجيمينت_ريكويست": "pydifact.syntax.v4.AcknowledgementRequest",
    "بيديفاكت_سينتاكس_ف_4_بروسيسينج_بريوريتي_كود": "pydifact.syntax.v4.ProcessingPriorityCode",
    "بيديفاكت_سينتاكس_ف_4_ترانسفير_بوسيتيون": "pydifact.syntax.v4.TransferPosition",
    "بيديفاكت_سينتاكس_ف_4_تشاراكتير_ينكودينج": "pydifact.syntax.v4.CharacterEncoding",
    "بيديفاكت_سينتاكس_ف_4_تيست_ينديكاتور": "pydifact.syntax.v4.TestIndicator",
    "بيديفاكت_سينتاكس_ف_4_دوبليكات_ينديكاتور": "pydifact.syntax.v4.DuplicateIndicator",
    "بيديفاكت_سينتاكس_ف_4_سيرفيك_سيجمينت_تاج": "pydifact.syntax.v4.ServiceSegmentTag",
    "بيديفاكت_سينتاكس_ف_4_سيرفيك_كود_قائمة_ديريكتوري_فيرسيون_رقم": "pydifact.syntax.v4.ServiceCodeListDirectoryVersionNumber",
    "بيديفاكت_سينتاكس_ف_4_سيكتيون_يدينتيفيكاتيون": "pydifact.syntax.v4.SectionIdentification",
    "بيديفاكت_سينتاكس_ف_4_سينتاكس_خطأ": "pydifact.syntax.v4.SyntaxError",
    "بيديفاكت_سينتاكس_ف_4_سينتاكس_يدينتيفير": "pydifact.syntax.v4.SyntaxIdentifier",
    "بيديفاكت_سينتاكس_ف_4_كونترولينج_اجينسي": "pydifact.syntax.v4.ControllingAgency",
    "بيديفاكت_سينتاكس_ف_4_ميساج_اوثينتيكاتيون_كود": "pydifact.syntax.v4.MessageAuthenticationCode",
    "بيديفاكت_سينتاكس_ف_4_ميساج_اوثينتيكاتيون_كود_كواليفير": "pydifact.syntax.v4.MessageAuthenticationCodeQualifier",
    "بيديفاكت_سينتاكس_ف_4_ميساج_ريليس_رقم": "pydifact.syntax.v4.MessageReleaseNumber",
    "بيديفاكت_سينتاكس_ف_4_ميساج_فيرسيون_رقم": "pydifact.syntax.v4.MessageVersionNumber",
    "بيديفاكت_سينتاكس_ف_4_ميساج_نوع": "pydifact.syntax.v4.MessageType",
    "بيديفاكت_سينتاكس_ف_4_ميساج_نوع_سوب_فونكتيون_يدينتيفيكاتيون": "pydifact.syntax.v4.MessageTypeSubFunctionIdentification",
    "بيديفاكت_سينتاكس_ف_4_يدينتيفيكاتيون_كود_كواليفير": "pydifact.syntax.v4.IdentificationCodeQualifier",
    "بيديفاكت_سينتاكس_ف_4_ينتيرتشانج_اجريمينت_يدينتيفير": "pydifact.syntax.v4.InterchangeAgreementIdentifier",
    "بيديفاكت_سينتاكس_ف_4_ينتيرتشانج_ريسيبينت_يدينتيفيكاتيون": "pydifact.syntax.v4.InterchangeRecipientIdentification",
    "بيديفاكت_سينتاكس_ف_4_ينتيرتشانج_ريسيبينت_ينتيرنال_سوب_يدينتيفيكاتيون": "pydifact.syntax.v4.InterchangeRecipientInternalSubIdentification",
    "بيديفاكت_سينتاكس_ف_4_ينتيرتشانج_ريسيبينت_ينتيرنال_يدينتيفيكاتيون": "pydifact.syntax.v4.InterchangeRecipientInternalIdentification",
    "بيديفاكت_سينتاكس_ف_4_ينتيرتشانج_سيندير_ينتيرنال_سوب_يدينتيفيكاتيون": "pydifact.syntax.v4.InterchangeSenderInternalSubIdentification",
    "بيديفاكت_سينتاكس_ف_4_ينتيرتشانج_سيندير_ينتيرنال_يدينتيفيكاتيون": "pydifact.syntax.v4.InterchangeSenderInternalIdentification",
    "بيديفاكت_سينتاكس_ف_4_ينتيرتشانج_كونترول_ريفيرينك": "pydifact.syntax.v4.InterchangeControlReference",
    "بيديفاكت_سينتاكس_كومون_اسيرت_ا": "pydifact.syntax.common.assert_a",
    "بيديفاكت_سينتاكس_كومون_اسيرت_ا_أقصى": "pydifact.syntax.common.assert_a_max",
    "بيديفاكت_سينتاكس_كومون_اسيرت_ان": "pydifact.syntax.common.assert_an",
    "بيديفاكت_سينتاكس_كومون_اسيرت_ان_أقصى": "pydifact.syntax.common.assert_an_max",
    "بيديفاكت_سينتاكس_كومون_اسيرت_فورمات": "pydifact.syntax.common.assert_format",
    "بيديفاكت_سينتاكس_كومون_اسيرت_ن": "pydifact.syntax.common.assert_n",
    "بيديفاكت_سينتاكس_كومون_اسيرت_ن_أقصى": "pydifact.syntax.common.assert_n_max",
    "بيديفاكت_سينتاكس_كومون_بيانات_يليمينت": "pydifact.syntax.common.DataElement",
    "بيديفاكت_سينتاكس_كومون_بيانات_يليمينت_فاكتوري": "pydifact.syntax.common.DataElementFactory",
    "بيديفاكت_سينتاكس_كومون_بيانات_يليمينت_فاكتوري_إنشاء_بيانات_يليمينت": "pydifact.syntax.common.DataElementFactory.create_data_element",
    "بيديفاكت_سينتاكس_كومون_بيانات_يليمينت_فاليدات": "pydifact.syntax.common.DataElement.validate",
    "بيديفاكت_سينتاكس_كومون_سينتاكس_فيرسيون_رقم": "pydifact.syntax.common.SyntaxVersionNumber",
    "بيديفاكت_سينتاكس_كومون_كود": "pydifact.syntax.common.Code",
    "بيديفاكت_سينتاكس_كومون_كومبوسيت_بيانات_يليمينت": "pydifact.syntax.common.CompositeDataElement",
    "بيديفاكت_سينتاكس_كومون_كومبوسيت_بيانات_يليمينت_فاليدات": "pydifact.syntax.common.CompositeDataElement.validate",
    "بيديفاكت_سينتاكس_كومون_هل_يديفاكت_الفانوم": "pydifact.syntax.common.is_edifact_alphanum",
    "بيديفاكت_كونترول_تشاراكتيرس_تشاراكتيرس": "pydifact.control.characters.Characters",
    "بيديفاكت_كونترول_تشاراكتيرس_تشاراكتيرس_فروم_نص": "pydifact.control.characters.Characters.from_str",
    "بيديفاكت_كونترول_تشاراكتيرس_تشاراكتيرس_ويث_كونترول_تشاراكتير": "pydifact.control.characters.Characters.with_control_character",
    "بيديفاكت_وتيلس_جلب_سينتاكس_ريليس_فيرسيون": "pydifact.utils.get_syntax_release_version",
    "بيديفاكت_يكسيبتيونس_EDI_سينتاكس_خطأ": "pydifact.exceptions.EDISyntaxError",
    "بيديفاكت_يكسيبتيونس_فاليداتيون_خطأ": "pydifact.exceptions.ValidationError",
    "بيديفاكت_يكسيبتيونس_ميسينج_يمبليمينتاتيون_وارنينج": "pydifact.exceptions.MissingImplementationWarning",
}

PYDIFACT_CONSTS = {
    "بيديفاكت_بارسير_EDI_افتراضي_ديريكتوري": "pydifact.parser.EDI_DEFAULT_DIRECTORY",
    "بيديفاكت_بارسير_EDI_افتراضي_سينتاكس": "pydifact.parser.EDI_DEFAULT_SYNTAX",
    "بيديفاكت_بارسير_EDI_افتراضي_فيرسيون": "pydifact.parser.EDI_DEFAULT_VERSION",
    "بيديفاكت_سيجمينتس_EDI_افتراضي_ديريكتوري": "pydifact.segments.EDI_DEFAULT_DIRECTORY",
    "بيديفاكت_سيجمينتس_EDI_افتراضي_سينتاكس": "pydifact.segments.EDI_DEFAULT_SYNTAX",
    "بيديفاكت_سيجمينتس_EDI_افتراضي_فيرسيون": "pydifact.segments.EDI_DEFAULT_VERSION",
    "بيديفاكت_سيجمينتس_M": "pydifact.segments.M",
    "بيديفاكت_سيجمينتكوليكتيون_ميساج_فوتير_TAG": "pydifact.segmentcollection.Message.FOOTER_TAG",
    "بيديفاكت_سيجمينتكوليكتيون_ميساج_هيدير_TAG": "pydifact.segmentcollection.Message.HEADER_TAG",
    "بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_فوتير_TAG": "pydifact.segmentcollection.Interchange.FOOTER_TAG",
    "بيديفاكت_سيجمينتكوليكتيون_ينتيرتشانج_هيدير_TAG": "pydifact.segmentcollection.Interchange.HEADER_TAG",
    "بيديفاكت_سينتاكس_ف_1_C": "pydifact.syntax.v1.C",
    "بيديفاكت_سينتاكس_ف_1_M": "pydifact.syntax.v1.M",
    "بيديفاكت_سينتاكس_ف_4_C": "pydifact.syntax.v4.C",
    "بيديفاكت_سينتاكس_ف_4_M": "pydifact.syntax.v4.M",
    "بيديفاكت_سينتاكس_كومون_EDI_افتراضي_فيرسيون": "pydifact.syntax.common.EDI_DEFAULT_VERSION",
    "بيديفاكت_سينتاكس_كومون_M": "pydifact.syntax.common.M",
    "بيديفاكت_كونستانتس_C": "pydifact.constants.C",
    "بيديفاكت_كونستانتس_EDI_افتراضي_ديريكتوري": "pydifact.constants.EDI_DEFAULT_DIRECTORY",
    "بيديفاكت_كونستانتس_EDI_افتراضي_سينتاكس": "pydifact.constants.EDI_DEFAULT_SYNTAX",
    "بيديفاكت_كونستانتس_EDI_افتراضي_فيرسيون": "pydifact.constants.EDI_DEFAULT_VERSION",
    "بيديفاكت_كونستانتس_M": "pydifact.constants.M",
}

IMPORT_MODULES = ['pydifact', 'pydifact.constants', 'pydifact.control.characters', 'pydifact.exceptions', 'pydifact.parser', 'pydifact.segmentcollection', 'pydifact.segments', 'pydifact.serializer', 'pydifact.syntax.common', 'pydifact.syntax.v1', 'pydifact.syntax.v2', 'pydifact.syntax.v3', 'pydifact.syntax.v4', 'pydifact.token', 'pydifact.tokenizer', 'pydifact.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pydifact)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDIFACT_HELP = [
    "# pydifact - مكتبة pydifact للغة APL",
]

_PYDIFACT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydifact_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDIFACT_CONSTS:
        return PYDIFACT_CONSTS[word]
    if word in PYDIFACT_FUNCS:
        return PYDIFACT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDIFACT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDIFACT_TOKEN.sub(_pydifact_replace, text)
