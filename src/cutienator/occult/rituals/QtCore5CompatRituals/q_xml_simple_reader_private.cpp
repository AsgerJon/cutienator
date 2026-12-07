//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/6.12.0/QtCore5Compat/private/qxml_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore5Compat/qxml.h>
#include <QtCore5Compat/QtCore5Compat>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qxml_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/qxml.h>
#include <QtCore5Compat/private/qxml_p.h>
#if QT_CONFIG(textcodec)
#include <QtCore5Compat/qtextcodec.h>
#endif
#include <QtCore/qbuffer.h>
#if QT_CONFIG(regularexpression)
#include <QtCore/qregularexpression.h>
#endif
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <QtCore/qstack.h>
#include <QtCore/qvarlengtharray.h>
#include <QtCore/qdebug.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 27, as local:qxml.cpp:XMLERR_OK
#define XMLERR_OK                         QT_TRANSLATE_NOOP("QXml", "no error occurred")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 29, as local:qxml.cpp:XMLERR_UNEXPECTEDEOF
#define XMLERR_UNEXPECTEDEOF              QT_TRANSLATE_NOOP("QXml", "unexpected end of file")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 31, as local:qxml.cpp:XMLERR_ERRORPARSINGELEMENT
#define XMLERR_ERRORPARSINGELEMENT        QT_TRANSLATE_NOOP("QXml", "error occurred while parsing element")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 32, as local:qxml.cpp:XMLERR_TAGMISMATCH
#define XMLERR_TAGMISMATCH                QT_TRANSLATE_NOOP("QXml", "tag mismatch")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 33, as local:qxml.cpp:XMLERR_ERRORPARSINGCONTENT
#define XMLERR_ERRORPARSINGCONTENT        QT_TRANSLATE_NOOP("QXml", "error occurred while parsing content")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 34, as local:qxml.cpp:XMLERR_UNEXPECTEDCHARACTER
#define XMLERR_UNEXPECTEDCHARACTER        QT_TRANSLATE_NOOP("QXml", "unexpected character")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 44, as local:qxml.cpp:XMLERR_INTERNALGENERALENTITYINDTD
#define XMLERR_INTERNALGENERALENTITYINDTD QT_TRANSLATE_NOOP("QXml", "internal general entity reference not allowed in DTD")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 45, as local:qxml.cpp:XMLERR_EXTERNALGENERALENTITYINAV
#define XMLERR_EXTERNALGENERALENTITYINAV  QT_TRANSLATE_NOOP("QXml", "external parsed general entity reference not allowed in attribute value")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 46, as local:qxml.cpp:XMLERR_EXTERNALGENERALENTITYINDTD
#define XMLERR_EXTERNALGENERALENTITYINDTD QT_TRANSLATE_NOOP("QXml", "external parsed general entity reference not allowed in DTD")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 47, as local:qxml.cpp:XMLERR_UNPARSEDENTITYREFERENCE
#define XMLERR_UNPARSEDENTITYREFERENCE    QT_TRANSLATE_NOOP("QXml", "unparsed entity reference in wrong context")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 48, as local:qxml.cpp:XMLERR_RECURSIVEENTITIES
#define XMLERR_RECURSIVEENTITIES          QT_TRANSLATE_NOOP("QXml", "recursive entities")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 49, as local:qxml.cpp:XMLERR_ERRORINTEXTDECL
#define XMLERR_ERRORINTEXTDECL            QT_TRANSLATE_NOOP("QXml", "error in the text declaration of an external entity")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 56, as local:qxml.cpp:clear
namespace {
inline template <typename Container>
void clear(Container &c) { c = Container(); }
}  // namespace

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 76, as local:qxml.cpp:cltUnknown
static const signed char cltUnknown = 14;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 161, as local:qxml.cpp:stripTextDecl
static bool stripTextDecl(QString& str)
{
    QLatin1String textDeclStart("<?xml");
    if (str.startsWith(textDeclStart)) {
#if QT_CONFIG(regularexpression)
        QRegularExpression textDecl(QString::fromLatin1(
            "^<\\?xml\\s+"
            "(version\\s*=\\s*((['\"])[-a-zA-Z0-9_.:]+\\3))?"
            "\\s*"
            "(encoding\\s*=\\s*((['\"])[A-Za-z][-a-zA-Z0-9_.]*\\6))?"
            "\\s*\\?>"
        ));
        QString strTmp = str.replace(textDecl, QLatin1String(""));
        if (strTmp.size() != str.size())
            return false; // external entity has wrong TextDecl
        str = strTmp;
#else
        return false;
#endif
    }
    return true;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 393, as local:qxml.cpp:QXmlSimpleReaderLocator
class QXmlSimpleReaderLocator : public QXmlLocator
{
public:
    QXmlSimpleReaderLocator(QXmlSimpleReader* parent)
    {
        reader = parent;
    }
    ~QXmlSimpleReaderLocator()
    {
    }

    int columnNumber() const override
    {
        return (reader->d_ptr->columnNr == -1 ? -1 : reader->d_ptr->columnNr + 1);
    }
    int lineNumber() const override
    {
        return (reader->d_ptr->lineNr == -1 ? -1 : reader->d_ptr->lineNr + 1);
    }

private:
    QXmlSimpleReader *reader;
};

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 423, as local:qxml.cpp:NamespaceMap
typedef QMap<QString, QString> NamespaceMap;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 425, as local:qxml.cpp:QXmlNamespaceSupportPrivate
class QXmlNamespaceSupportPrivate
{
public:
    QXmlNamespaceSupportPrivate()
    {
        ns.insert(QLatin1String("xml"), QLatin1String("http://www.w3.org/XML/1998/namespace")); // the XML namespace
    }

    ~QXmlNamespaceSupportPrivate()
    {
    }

    QStack<NamespaceMap> nsStack;
    NamespaceMap ns;
};

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 2495, as local:qxml.cpp:ItemInitState
constexpr int ItemInitState = 0;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 2850, as local:qxml.cpp:is_S
static inline bool is_S(QChar ch)
{
    ushort uc = ch.unicode();
    return (uc == ' ' || uc == '\t' || uc == '\n' || uc == '\r');
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 2856, as local:qxml.cpp:NameChar
enum NameChar { NameBeginning, NameNotBeginning, NotName };

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7691, as local:qxml.cpp:updateValue
inline static void updateValue(QString &value, const QChar *array, int &arrayPos, int &valueLen)
{
    value.resize(valueLen + arrayPos);
    memcpy(value.data() + valueLen, array, arrayPos * sizeof(QChar));
    valueLen += arrayPos;
    arrayPos = 0;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7716, as _ZN23QXmlSimpleReaderPrivate10stringAddCE5QChar
inline void QXmlSimpleReaderPrivate::stringAddC(QChar ch)
{
    if (stringArrayPos == 256)
        updateValue(stringValue, stringArray, stringArrayPos, stringValueLen);
    stringArray[stringArrayPos++] = ch;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7722, as _ZN23QXmlSimpleReaderPrivate8nameAddCE5QChar
inline void QXmlSimpleReaderPrivate::nameAddC(QChar ch)
{
    if (nameArrayPos == 256)
        updateValue(nameValue, nameArray, nameArrayPos, nameValueLen);
    nameArray[nameArrayPos++] = ch;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7728, as _ZN23QXmlSimpleReaderPrivate7refAddCE5QChar
inline void QXmlSimpleReaderPrivate::refAddC(QChar ch)
{
    if (refArrayPos == 256)
        updateValue(refValue, refArray, refArrayPos, refValueLen);
    refArray[refArrayPos++] = ch;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7669, as _ZN23QXmlSimpleReaderPrivate11parseFailedEMS_FbvEi
inline void QXmlSimpleReaderPrivate::parseFailed(ParseFunction where, int state)
{
    if (parseStack != nullptr && error.isNull()) {
        pushParseState(where, state);
    }
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 6180, as _ZN23QXmlSimpleReaderPrivate19parseChoiceSeqFrameERi
inline QXmlSimpleReaderPrivate::FrameParseResult QXmlSimpleReaderPrivate::parseChoiceSeqFrame(int &state)
{
    const signed char Init             = 0;
    const signed char Ws1              = 1; // eat whitespace
    const signed char CoS              = 2; // choice or set
    const signed char Ws2              = 3; // eat whitespace
    const signed char More             = 4; // more cp to read
    const signed char Name             = 5; // read name
    const signed char Done             = 6; //

    const signed char InpWs            = 0; // S
    const signed char InpOp            = 1; // (
    const signed char InpCp            = 2; //)
    const signed char InpQm            = 3; // ?
    const signed char InpAst           = 4; // *
    const signed char InpPlus          = 5; // +
    const signed char InpPipe          = 6; // |
    const signed char InpComm          = 7; // ,
    const signed char InpUnknown       = 8;

    static const signed char table[6][9] = {
     /*  InpWs   InpOp  InpCp  InpQm  InpAst  InpPlus  InpPipe  InpComm  InpUnknown */
        { -1,     Ws1,   -1,    -1,    -1,     -1,      -1,      -1,      Name  }, // Init
        { -1,     CoS,   -1,    -1,    -1,     -1,      -1,      -1,      CoS   }, // Ws1
        { Ws2,    -1,    Done,  Ws2,   Ws2,    Ws2,     More,    More,    -1    }, // CS
        { -1,     -1,    Done,  -1,    -1,     -1,      More,    More,    -1    }, // Ws2
        { -1,     Ws1,   -1,    -1,    -1,     -1,      -1,      -1,      Name  }, // More (same as Init)
        { Ws2,    -1,    Done,  Ws2,   Ws2,    Ws2,     More,    More,    -1    }  // Name (same as CS)
    };
    static_assert(Init == ItemInitState);
    signed char input;

    for (;;) {
        switch (state) {
            case Done:
                return FrameParseResult::Done;
            case -1:
                // Error
                reportParseError(QLatin1String(XMLERR_UNEXPECTEDCHARACTER));
                return FrameParseResult::Failed;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseChoiceSeq, state);
            return FrameParseResult::Failed;
        }
        if (is_S(c)) {
            input = InpWs;
        } else if (c == QLatin1Char('(')) {
            input = InpOp;
        } else if (c == QLatin1Char(')')) {
            input = InpCp;
        } else if (c == QLatin1Char('?')) {
            input = InpQm;
        } else if (c == QLatin1Char('*')) {
            input = InpAst;
        } else if (c == QLatin1Char('+')) {
            input = InpPlus;
        } else if (c == QLatin1Char('|')) {
            input = InpPipe;
        } else if (c == QLatin1Char(',')) {
            input = InpComm;
        } else {
            input = InpUnknown;
        }
        state = table[state][input];

        switch (state) {
            case Ws1:
                if (!next_eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseChoiceSeq, state);
                    return FrameParseResult::Failed;
                }
                break;
            case CoS:
                // a nested choice or seq follows
                return FrameParseResult::EnterChoiceSeq;
            case Ws2:
                if (!next_eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseChoiceSeq, state);
                    return FrameParseResult::Failed;
                }
                break;
            case More:
                if (!next_eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseChoiceSeq, state);
                    return FrameParseResult::Failed;
                }
                break;
            case Name:
                parseName_useRef = false;
                if (!parseName()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseChoiceSeq, state);
                    return FrameParseResult::Failed;
                }
                break;
            case Done:
                next();
                break;
        }
    }
    return FrameParseResult::Failed;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7705, as _ZN23QXmlSimpleReaderPrivate4nameEv
inline const QString& QXmlSimpleReaderPrivate::name()
{
    updateValue(nameValue, nameArray, nameArrayPos, nameValueLen);
    return nameValue;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7710, as _ZN23QXmlSimpleReaderPrivate3refEv
inline const QString& QXmlSimpleReaderPrivate::ref()
{
    updateValue(refValue, refArray, refArrayPos, refValueLen);
    return refValue;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 2502, as _ZN23QXmlSimpleReaderPrivate19tryUnwindParseStackEMS_FbvE
inline int QXmlSimpleReaderPrivate::tryUnwindParseStack(ParseState::ParseFunction func)
{
    int state;
    if (parseStack == nullptr || parseStack->isEmpty()) {
        state = ItemInitState;
    } else {
        state = parseStack->pop().state;
#if defined(QT_QXML_DEBUG)
        qDebug("QXmlSimpleReader: %s (cont) in state %d",
               func == &QXmlSimpleReaderPrivate::parseProlog ?       "parseProlog" :
               func == &QXmlSimpleReaderPrivate::parseElement ?      "parseElement" :
               func == &QXmlSimpleReaderPrivate::parseContent ?      "parseContent" :
               func == &QXmlSimpleReaderPrivate::parseMisc ?         "parseMisc" :
               func == &QXmlSimpleReaderPrivate::parsePI ?           "parsePI" :
               func == &QXmlSimpleReaderPrivate::parseDoctype ?      "parseDoctype" :
               func == &QXmlSimpleReaderPrivate::parseExternalID ?   "parseExternalID" :
               func == &QXmlSimpleReaderPrivate::parseMarkupdecl ?   "parseMarkupdecl" :
               func == &QXmlSimpleReaderPrivate::parsePEReference ?  "parsePEReference" :
               func == &QXmlSimpleReaderPrivate::parseAttlistDecl ?  "parseAttlistDecl" :
               func == &QXmlSimpleReaderPrivate::parseAttType ?      "parseAttType" :
               func == &QXmlSimpleReaderPrivate::parseAttValue ?     "parseAttValue" :
               func == &QXmlSimpleReaderPrivate::parseElementDecl ?  "parseElementDecl" :
               func == &QXmlSimpleReaderPrivate::parseNotationDecl ? "parseNotationDecl" :
               func == &QXmlSimpleReaderPrivate::parseChoiceSeq ?    "parseChoiceSeq" :
               func == &QXmlSimpleReaderPrivate::parseEntityDecl ?   "parseEntityDecl" :
               func == &QXmlSimpleReaderPrivate::parseEntityValue ?  "parseEntityValue" :
               func == &QXmlSimpleReaderPrivate::parseComment ?      "parseComment" :
               func == &QXmlSimpleReaderPrivate::parseAttribute ?    "parseAttribute" :
               func == &QXmlSimpleReaderPrivate::parseName ?         "parseName" :
               func == &QXmlSimpleReaderPrivate::parseNmtoken ?      "parseNmtoken" :
               func == &QXmlSimpleReaderPrivate::parseReference ?    "parseReference" :
               func == &QXmlSimpleReaderPrivate::parseString ?       "parseString" :
               /* else */                                            "<unknown function>",
               state);
#endif
        if (!resumeSuspendedCall()) {
            parseFailed(func, state);
            return -1;
        }
    }

    return state;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 2461, as _ZN23QXmlSimpleReaderPrivateD1Ev
inline QXmlSimpleReaderPrivate::~QXmlSimpleReaderPrivate()
{
    delete parseStack;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 2441, as _ZN23QXmlSimpleReaderPrivateC1EP16QXmlSimpleReader
inline QXmlSimpleReaderPrivate::QXmlSimpleReaderPrivate(QXmlSimpleReader *reader)
{
    q_ptr = reader;
    parseStack = nullptr;

    locator.reset(new QXmlSimpleReaderLocator(reader));
    entityRes  = nullptr;
    dtdHnd     = nullptr;
    contentHnd = nullptr;
    errorHnd   = nullptr;
    lexicalHnd = nullptr;
    declHnd    = nullptr;

    // default feature settings
    useNamespaces = true;
    useNamespacePrefixes = false;
    reportWhitespaceCharData = true;
    reportEntities = false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 2466, as _ZN23QXmlSimpleReaderPrivate22initIncrementalParsingEv
inline void QXmlSimpleReaderPrivate::initIncrementalParsing()
{
    if (parseStack)
        parseStack->clear();
    else
        parseStack = new QStack<ParseState>;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7700, as _ZN23QXmlSimpleReaderPrivate6stringEv
inline const QString& QXmlSimpleReaderPrivate::string()
{
    updateValue(stringValue, stringArray, stringArrayPos, stringValueLen);
    return stringValue;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 2427, as _ZN23QXmlSimpleReaderPrivate11stringClearEv
inline void QXmlSimpleReaderPrivate::stringClear()
{
    stringValueLen = 0; stringArrayPos = 0;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 2431, as _ZN23QXmlSimpleReaderPrivate9nameClearEv
inline void QXmlSimpleReaderPrivate::nameClear()
{
    nameValueLen = 0; nameArrayPos = 0;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 2436, as _ZN23QXmlSimpleReaderPrivate8refClearEv
inline void QXmlSimpleReaderPrivate::refClear()
{
    refValueLen = 0; refArrayPos = 0;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7511, as _ZN23QXmlSimpleReaderPrivate4nextEv
inline void QXmlSimpleReaderPrivate::next()
{
    int count = xmlRefStack.size();
    while (count != 0) {
        if (xmlRefStack.top().isEmpty()) {
            xmlRefStack.pop_back();
            count--;
        } else {
            c = xmlRefStack.top().next();
            return;
        }
    }

    // the following could be written nicer, but since it is a time-critical
    // function, rather optimize for speed
    ushort uc = c.unicode();
    c = inputSource->next();
    // If we are not incremental parsing, we just skip over EndOfData chars to give the
    // parser an uninterrupted stream of document chars.
    if (c == QXmlInputSource::EndOfData && parseStack == nullptr)
        c = inputSource->next();
    if (uc == '\n') {
        lineNr++;
        columnNr = -1;
    } else if (uc == '\r') {
        if (c != QLatin1Char('\n')) {
            lineNr++;
            columnNr = -1;
        }
    }
    ++columnNr;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 2422, as _ZN23QXmlSimpleReaderPrivate5atEndEv
inline bool QXmlSimpleReaderPrivate::atEnd()
{
    return (c.unicode()|0x0001) == 0xffff;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7579, as _ZN23QXmlSimpleReaderPrivate4initEPK15QXmlInputSource
inline void QXmlSimpleReaderPrivate::init(const QXmlInputSource *i)
{
    lineNr = 0;
    columnNr = -1;
    inputSource = const_cast<QXmlInputSource *>(i);
    initData();

    externParameterEntities.clear();
    parameterEntities.clear();
    externEntities.clear();
    entities.clear();

    clear(tags);

    doctype.clear();
    xmlVersion.clear();
    encoding.clear();
    standalone = QXmlSimpleReaderPrivate::Unknown;
    error.clear();
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7604, as _ZN23QXmlSimpleReaderPrivate8initDataEv
inline void QXmlSimpleReaderPrivate::initData()
{
    c = QXmlInputSource::EndOfData;
    xmlRefStack.clear();
    next();
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7615, as _ZNK23QXmlSimpleReaderPrivate11entityExistERK7QString
inline bool QXmlSimpleReaderPrivate::entityExist(const QString& e) const
{
    if ( parameterEntities.find(e) == parameterEntities.end() &&
          externParameterEntities.find(e) == externParameterEntities.end() &&
          externEntities.find(e) == externEntities.end() &&
          entities.find(e) == entities.end()) {
        return false;
    } else {
        return true;
    }
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 3856, as _ZN23QXmlSimpleReaderPrivate22processElementEmptyTagEv
inline bool QXmlSimpleReaderPrivate::processElementEmptyTag()
{
    QString uri, lname;
    // pop the stack and call the handler
    if (contentHnd) {
        if (useNamespaces) {
            // report startElement first...
            namespaceSupport.processName(tags.top(), false, uri, lname);
            if (!contentHnd->startElement(uri, lname, tags.top(), attList)) {
                reportParseError(contentHnd->errorString());
                return false;
            }
            // ... followed by endElement...
            const bool endElementReturnedFalse = !contentHnd->endElement(uri, lname, tags.top());
            tags.pop();
            if (endElementReturnedFalse) {
                reportParseError(contentHnd->errorString());
                return false;
            }
            // ... followed by endPrefixMapping
            QStringList prefixesBefore, prefixesAfter;
            if (contentHnd) {
                prefixesBefore = namespaceSupport.prefixes();
            }
            namespaceSupport.popContext();
            // call the handler for prefix mapping
            prefixesAfter = namespaceSupport.prefixes();
            for (QStringList::Iterator it = prefixesBefore.begin(); it != prefixesBefore.end(); ++it) {
                if (!prefixesAfter.contains(*it)) {
                    if (!contentHnd->endPrefixMapping(*it)) {
                        reportParseError(contentHnd->errorString());
                        return false;
                    }
                }
            }
        } else {
            // report startElement first...
            if (!contentHnd->startElement(QString(), QString(), tags.top(), attList)) {
                reportParseError(contentHnd->errorString());
                return false;
            }
            // ... followed by endElement
            const bool endElementReturnedFalse = !contentHnd->endElement(QString(), QString(), tags.top());
            tags.pop();
            if (endElementReturnedFalse) {
                reportParseError(contentHnd->errorString());
                return false;
            }
        }
    } else {
        tags.pop();
        namespaceSupport.popContext();
    }
    return true;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 3964, as _ZN23QXmlSimpleReaderPrivate23processElementAttributeEv
inline bool QXmlSimpleReaderPrivate::processElementAttribute()
{
    QString uri, lname, prefix;
    const QString &name = QXmlSimpleReaderPrivate::name();
    const QString &string = QXmlSimpleReaderPrivate::string();

    // add the attribute to the list
    if (useNamespaces) {
        // is it a namespace declaration?
        namespaceSupport.splitName(name, prefix, lname);
        if (prefix == QLatin1String("xmlns")) {
            // namespace declaration
            namespaceSupport.setPrefix(lname, string);
            if (useNamespacePrefixes) {
                // according to http://www.w3.org/2000/xmlns/, the "prefix"
                // xmlns maps to the namespace name
                // http://www.w3.org/2000/xmlns/
                attList.append(name, QLatin1String("http://www.w3.org/2000/xmlns/"), lname, string);
            }
            // call the handler for prefix mapping
            if (contentHnd) {
                if (!contentHnd->startPrefixMapping(lname, string)) {
                    reportParseError(contentHnd->errorString());
                    return false;
                }
            }
        } else {
            // no namespace delcaration
            namespaceSupport.processName(name, true, uri, lname);
            attList.append(name, uri, lname, string);
        }
    } else {
        // no namespace support
        attList.append(name, uri, lname, string);
    }
    return true;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7225, as _ZN23QXmlSimpleReaderPrivate16processReferenceEv
inline bool QXmlSimpleReaderPrivate::processReference()
{
    QString reference = ref();
    if (reference == QLatin1String("amp")) {
        if (parseReference_context == InEntityValue) {
            // Bypassed
            stringAddC(QLatin1Char('&')); stringAddC(QLatin1Char('a')); stringAddC(QLatin1Char('m')); stringAddC(QLatin1Char('p')); stringAddC(QLatin1Char(';'));
        } else {
            // Included or Included in literal
            stringAddC(QLatin1Char('&'));
        }
        parseReference_charDataRead = true;
    } else if (reference == QLatin1String("lt")) {
        if (parseReference_context == InEntityValue) {
            // Bypassed
            stringAddC(QLatin1Char('&')); stringAddC(QLatin1Char('l')); stringAddC(QLatin1Char('t')); stringAddC(QLatin1Char(';'));
        } else {
            // Included or Included in literal
            stringAddC(QLatin1Char('<'));
        }
        parseReference_charDataRead = true;
    } else if (reference == QLatin1String("gt")) {
        if (parseReference_context == InEntityValue) {
            // Bypassed
            stringAddC(QLatin1Char('&')); stringAddC(QLatin1Char('g')); stringAddC(QLatin1Char('t')); stringAddC(QLatin1Char(';'));
        } else {
            // Included or Included in literal
            stringAddC(QLatin1Char('>'));
        }
        parseReference_charDataRead = true;
    } else if (reference == QLatin1String("apos")) {
        if (parseReference_context == InEntityValue) {
            // Bypassed
            stringAddC(QLatin1Char('&')); stringAddC(QLatin1Char('a')); stringAddC(QLatin1Char('p')); stringAddC(QLatin1Char('o')); stringAddC(QLatin1Char('s')); stringAddC(QLatin1Char(';'));
        } else {
            // Included or Included in literal
            stringAddC(QLatin1Char('\''));
        }
        parseReference_charDataRead = true;
    } else if (reference == QLatin1String("quot")) {
        if (parseReference_context == InEntityValue) {
            // Bypassed
            stringAddC(QLatin1Char('&')); stringAddC(QLatin1Char('q')); stringAddC(QLatin1Char('u')); stringAddC(QLatin1Char('o')); stringAddC(QLatin1Char('t')); stringAddC(QLatin1Char(';'));
        } else {
            // Included or Included in literal
            stringAddC(QLatin1Char('"'));
        }
        parseReference_charDataRead = true;
    } else {
        QMap<QString,QString>::Iterator it;
        it = entities.find(reference);
        if (it != entities.end()) {
            // "Internal General"
            switch (parseReference_context) {
                case InContent:
                    // Included
                    if (!insertXmlRef(*it, reference, false))
                        return false;
                    parseReference_charDataRead = false;
                    break;
                case InAttributeValue:
                    // Included in literal
                    if (!insertXmlRef(*it, reference, true))
                        return false;
                    parseReference_charDataRead = false;
                    break;
                case InEntityValue:
                    {
                        // Bypassed
                        stringAddC(QLatin1Char('&'));
                        for (int i=0; i<(int)reference.size(); i++) {
                            stringAddC(reference[i]);
                        }
                        stringAddC(QLatin1Char(';'));
                        parseReference_charDataRead = true;
                    }
                    break;
                case InDTD:
                    // Forbidden
                    parseReference_charDataRead = false;
                    reportParseError(QLatin1String(XMLERR_INTERNALGENERALENTITYINDTD));
                    return false;
            }
        } else {
            QMap<QString,QXmlSimpleReaderPrivate::ExternEntity>::Iterator itExtern;
            itExtern = externEntities.find(reference);
            if (itExtern == externEntities.end()) {
                // entity not declared
                // ### check this case for conformance
                if (parseReference_context == InEntityValue) {
                    // Bypassed
                    stringAddC(QLatin1Char('&'));
                    for (int i=0; i<(int)reference.size(); i++) {
                        stringAddC(reference[i]);
                    }
                    stringAddC(QLatin1Char(';'));
                    parseReference_charDataRead = true;
                } else {
                    // if we have some char data read, report it now
                    if (parseReference_context == InContent) {
                        if (contentCharDataRead) {
                            if (reportWhitespaceCharData || !string().simplified().isEmpty()) {
                                if (contentHnd != nullptr && !contentHnd->characters(string())) {
                                    reportParseError(contentHnd->errorString());
                                    return false;
                                }
                            }
                            stringClear();
                            contentCharDataRead = false;
                        }
                    }

                    if (contentHnd) {
                        skipped_entity_in_content = parseReference_context == InContent;
                        if (!contentHnd->skippedEntity(reference)) {
                            skipped_entity_in_content = false;
                            reportParseError(contentHnd->errorString());
                            return false; // error
                        }
                        skipped_entity_in_content = false;
                    }
                }
            } else if ((*itExtern).notation.isNull()) {
                // "External Parsed General"
                switch (parseReference_context) {
                    case InContent:
                        {
                            // Included if validating
                            bool skipIt = true;
                            if (entityRes) {
                                QXmlInputSource *ret = nullptr;
                                if (!entityRes->resolveEntity((*itExtern).publicId, (*itExtern).systemId, ret)) {
                                    delete ret;
                                    reportParseError(entityRes->errorString());
                                    return false;
                                }
                                if (ret) {
                                    QString xmlRefString;
                                    QString buffer = ret->data();
                                    while (!buffer.isEmpty()) {
                                        xmlRefString += buffer;
                                        ret->fetchData();
                                        buffer = ret->data();
                                    }

                                    delete ret;
                                    if (!stripTextDecl(xmlRefString)) {
                                        reportParseError(QLatin1String(XMLERR_ERRORINTEXTDECL));
                                        return false;
                                    }
                                    if (!insertXmlRef(xmlRefString, reference, false))
                                        return false;
                                    skipIt = false;
                                }
                            }
                            if (skipIt && contentHnd) {
                                skipped_entity_in_content = true;
                                if (!contentHnd->skippedEntity(reference)) {
                                    skipped_entity_in_content = false;
                                    reportParseError(contentHnd->errorString());
                                    return false; // error
                                }
                                skipped_entity_in_content = false;
                            }
                            parseReference_charDataRead = false;
                        } break;
                    case InAttributeValue:
                        // Forbidden
                        parseReference_charDataRead = false;
                        reportParseError(QLatin1String(XMLERR_EXTERNALGENERALENTITYINAV));
                        return false;
                    case InEntityValue:
                        {
                            // Bypassed
                            stringAddC(QLatin1Char('&'));
                            for (int i=0; i<(int)reference.size(); i++) {
                                stringAddC(reference[i]);
                            }
                            stringAddC(QLatin1Char(';'));
                            parseReference_charDataRead = true;
                        }
                        break;
                    case InDTD:
                        // Forbidden
                        parseReference_charDataRead = false;
                        reportParseError(QLatin1String(XMLERR_EXTERNALGENERALENTITYINDTD));
                        return false;
                }
            } else {
                // "Unparsed"
                // ### notify for "Occurs as Attribute Value" missing (but this is no reference, anyway)
                // Forbidden
                parseReference_charDataRead = false;
                reportParseError(QLatin1String(XMLERR_UNPARSEDENTITYREFERENCE));
                return false; // error
            }
        }
    }
    return true; // no error
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7484, as _ZN23QXmlSimpleReaderPrivate12insertXmlRefERK7QStringS2_b
inline bool QXmlSimpleReaderPrivate::insertXmlRef(const QString &data, const QString &name, bool inLiteral)
{
    if (inLiteral) {
        QString tmp = data;
        xmlRefStack.push(XmlRef(name, tmp.replace(QLatin1Char('\"'),
                            QLatin1String("&quot;")).replace(QLatin1Char('\''), QLatin1String("&apos;"))));
    } else {
        xmlRefStack.push(XmlRef(name, data));
    }
    int n = qMax(parameterEntities.size(), entities.size());
    if (xmlRefStack.size() > n+1) {
        // recursive entities
        reportParseError(QLatin1String(XMLERR_RECURSIVEENTITIES));
        return false;
    }
    if (reportEntities && lexicalHnd) {
        if (!lexicalHnd->startEntity(name)) {
            reportParseError(lexicalHnd->errorString());
            return false;
        }
    }
    return true;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 4315, as _ZN23QXmlSimpleReaderPrivate17reportEndEntitiesEv
inline bool QXmlSimpleReaderPrivate::reportEndEntities()
{
    int count = (int)xmlRefStack.size();
    while (count != 0 && xmlRefStack.top().isEmpty()) {
        if (contentHnd) {
            if (reportWhitespaceCharData || !string().simplified().isEmpty()) {
                if (!contentHnd->characters(string())) {
                    reportParseError(contentHnd->errorString());
                    return false;
                }
            }
        }
        stringClear();
        if (lexicalHnd) {
            if (!lexicalHnd->endEntity(xmlRefStack.top().name)) {
                reportParseError(lexicalHnd->errorString());
                return false;
            }
        }
        xmlRefStack.pop_back();
        count--;
    }
    return true;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7627, as _ZN23QXmlSimpleReaderPrivate16reportParseErrorERK7QString
inline void QXmlSimpleReaderPrivate::reportParseError(const QString& error)
{
    this->error = error;
    if (errorHnd) {
        if (this->error.isNull()) {
            const QXmlParseException ex(QLatin1String(XMLERR_OK), columnNr+1, lineNr+1,
                                        thisPublicId, thisSystemId);
            errorHnd->fatalError(ex);
        } else {
            const QXmlParseException ex(this->error, columnNr+1, lineNr+1,
                                        thisPublicId, thisSystemId);
            errorHnd->fatalError(ex);
        }
    }
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 6284, as _ZN23QXmlSimpleReaderPrivate29isExpandedEntityValueTooLargeEP7QString
inline bool QXmlSimpleReaderPrivate::isExpandedEntityValueTooLarge(QString *errorMessage)
{
    QString entityNameBuffer;

    // For every entity, check how many times all entity names were referenced in its value.
    for (QMap<QString,QString>::const_iterator toSearchIt = entities.constBegin();
         toSearchIt != entities.constEnd();
         ++toSearchIt) {
        const QString &toSearch = toSearchIt.key();

        // Don't check the same entities twice.
        if (!literalEntitySizes.contains(toSearch)) {
            // The amount of characters that weren't entity names, but literals, like 'X'.
            QString leftOvers = entities.value(toSearch);
            // How many times was entityName referenced by toSearch?
            for (QMap<QString,QString>::const_iterator referencedIt = entities.constBegin();
                 referencedIt != entities.constEnd();
                 ++referencedIt) {
                const QString &entityName = referencedIt.key();

                for (int i = 0; i < leftOvers.size() && i != -1; ) {
                    entityNameBuffer = QLatin1Char('&') + entityName + QLatin1Char(';');

                    i = leftOvers.indexOf(entityNameBuffer, i);
                    if (i != -1) {
                        leftOvers.remove(i, entityName.size() + 2);
                        // The entityName we're currently trying to find was matched in this string; increase our count.
                        ++referencesToOtherEntities[toSearch][entityName];
                    }
                }
            }
            literalEntitySizes[toSearch] = leftOvers.size();
        }
    }

    for (QHash<QString, QHash<QString, int> >::const_iterator entityIt = referencesToOtherEntities.constBegin();
         entityIt != referencesToOtherEntities.constEnd();
         ++entityIt) {
        const QString &entity = entityIt.key();

        QHash<QString, int>::iterator expandedIt = expandedSizes.find(entity);
        if (expandedIt == expandedSizes.end()) {
            expandedIt = expandedSizes.insert(entity, literalEntitySizes.value(entity));
            for (QHash<QString, int>::const_iterator referenceIt = entityIt->constBegin();
                 referenceIt != entityIt->constEnd();
                 ++referenceIt) {
                const QString &referenceTo = referenceIt.key();
                const int references = referencesToOtherEntities.value(entity).value(referenceTo);
                // The total size of an entity's value is the expanded size of all of its referenced entities, plus its literal size.
                *expandedIt += expandedSizes.value(referenceTo) * references + literalEntitySizes.value(referenceTo) * references;
            }

            if (*expandedIt > entityCharacterLimit) {
                if (errorMessage) {
                    *errorMessage = QString::fromLatin1("The XML entity \"%1\" expands to a string that is too large to process (%2 characters > %3).")
                        .arg(entity, QString::number(*expandedIt), QString::number(entityCharacterLimit));
                }
                return true;
            }
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 30, as local:qxml.cpp:XMLERR_MORETHANONEDOCTYPE
#define XMLERR_MORETHANONEDOCTYPE         QT_TRANSLATE_NOOP("QXml", "more than one document type definition")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 35, as local:qxml.cpp:XMLERR_INVALIDNAMEFORPI
#define XMLERR_INVALIDNAMEFORPI           QT_TRANSLATE_NOOP("QXml", "invalid name for processing instruction")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 36, as local:qxml.cpp:XMLERR_VERSIONEXPECTED
#define XMLERR_VERSIONEXPECTED            QT_TRANSLATE_NOOP("QXml", "version expected while reading the XML declaration")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 37, as local:qxml.cpp:XMLERR_WRONGVALUEFORSDECL
#define XMLERR_WRONGVALUEFORSDECL         QT_TRANSLATE_NOOP("QXml", "wrong value for standalone declaration")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 38, as local:qxml.cpp:XMLERR_EDECLORSDDECLEXPECTED
#define XMLERR_EDECLORSDDECLEXPECTED      QT_TRANSLATE_NOOP("QXml", "encoding declaration or standalone declaration expected while reading the XML declaration")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 39, as local:qxml.cpp:XMLERR_SDDECLEXPECTED
#define XMLERR_SDDECLEXPECTED             QT_TRANSLATE_NOOP("QXml", "standalone declaration expected while reading the XML declaration")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 40, as local:qxml.cpp:XMLERR_ERRORPARSINGDOCTYPE
#define XMLERR_ERRORPARSINGDOCTYPE        QT_TRANSLATE_NOOP("QXml", "error occurred while parsing document type definition")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 41, as local:qxml.cpp:XMLERR_LETTEREXPECTED
#define XMLERR_LETTEREXPECTED             QT_TRANSLATE_NOOP("QXml", "letter is expected")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 42, as local:qxml.cpp:XMLERR_ERRORPARSINGCOMMENT
#define XMLERR_ERRORPARSINGCOMMENT        QT_TRANSLATE_NOOP("QXml", "error occurred while parsing comment")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 43, as local:qxml.cpp:XMLERR_ERRORPARSINGREFERENCE
#define XMLERR_ERRORPARSINGREFERENCE      QT_TRANSLATE_NOOP("QXml", "error occurred while parsing reference")

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 62, as local:qxml.cpp:cltWS
static const signed char cltWS      =  0;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 63, as local:qxml.cpp:cltPer
static const signed char cltPer     =  1;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 64, as local:qxml.cpp:cltAmp
static const signed char cltAmp     =  2;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 65, as local:qxml.cpp:cltGt
static const signed char cltGt      =  3;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 66, as local:qxml.cpp:cltLt
static const signed char cltLt      =  4;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 67, as local:qxml.cpp:cltSlash
static const signed char cltSlash   =  5;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 68, as local:qxml.cpp:cltQm
static const signed char cltQm      =  6;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 69, as local:qxml.cpp:cltEm
static const signed char cltEm      =  7;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 70, as local:qxml.cpp:cltDash
static const signed char cltDash    =  8;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 71, as local:qxml.cpp:cltCB
static const signed char cltCB      =  9;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 72, as local:qxml.cpp:cltOB
static const signed char cltOB      = 10;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 73, as local:qxml.cpp:cltEq
static const signed char cltEq      = 11;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 74, as local:qxml.cpp:cltDq
static const signed char cltDq      = 12;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 75, as local:qxml.cpp:cltSq
static const signed char cltSq      = 13;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 79, as local:qxml.cpp:charLookupTable
static const signed char charLookupTable[256]={
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0x00 - 0x07
    cltUnknown, // 0x08
    cltWS,      // 0x09 \t
    cltWS,      // 0x0A \n
    cltUnknown, // 0x0B
    cltUnknown, // 0x0C
    cltWS,      // 0x0D \r
    cltUnknown, // 0x0E
    cltUnknown, // 0x0F
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0x17 - 0x16
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0x18 - 0x1F
    cltWS,      // 0x20 Space
    cltEm,      // 0x21 !
    cltDq,      // 0x22 "
    cltUnknown, // 0x23
    cltUnknown, // 0x24
    cltPer,     // 0x25 %
    cltAmp,     // 0x26 &
    cltSq,      // 0x27 '
    cltUnknown, // 0x28
    cltUnknown, // 0x29
    cltUnknown, // 0x2A
    cltUnknown, // 0x2B
    cltUnknown, // 0x2C
    cltDash,    // 0x2D -
    cltUnknown, // 0x2E
    cltSlash,   // 0x2F /
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0x30 - 0x37
    cltUnknown, // 0x38
    cltUnknown, // 0x39
    cltUnknown, // 0x3A
    cltUnknown, // 0x3B
    cltLt,      // 0x3C <
    cltEq,      // 0x3D =
    cltGt,      // 0x3E >
    cltQm,      // 0x3F ?
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0x40 - 0x47
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0x48 - 0x4F
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0x50 - 0x57
    cltUnknown, // 0x58
    cltUnknown, // 0x59
    cltUnknown, // 0x5A
    cltOB,      // 0x5B [
    cltUnknown, // 0x5C
    cltCB,      // 0x5D]
    cltUnknown, // 0x5E
    cltUnknown, // 0x5F
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0x60 - 0x67
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0x68 - 0x6F
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0x70 - 0x77
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0x78 - 0x7F
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0x80 - 0x87
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0x88 - 0x8F
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0x90 - 0x97
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0x98 - 0x9F
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0xA0 - 0xA7
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0xA8 - 0xAF
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0xB0 - 0xB7
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0xB8 - 0xBF
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0xC0 - 0xC7
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0xC8 - 0xCF
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0xD0 - 0xD7
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0xD8 - 0xDF
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0xE0 - 0xE7
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0xE8 - 0xEF
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, // 0xF0 - 0xF7
    cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown, cltUnknown  // 0xF8 - 0xFF
};

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 2858, as local:qxml.cpp:Begi
static const char Begi = (char)NameBeginning;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 2859, as local:qxml.cpp:NtBg
static const char NtBg = (char)NameNotBeginning;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 2860, as local:qxml.cpp:NotN
static const char NotN = (char)NotName;

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 2862, as local:qxml.cpp:nameCharTable
static const char nameCharTable[128] =
{
// 0x00
    NotN, NotN, NotN, NotN, NotN, NotN, NotN, NotN,
    NotN, NotN, NotN, NotN, NotN, NotN, NotN, NotN,
// 0x10
    NotN, NotN, NotN, NotN, NotN, NotN, NotN, NotN,
    NotN, NotN, NotN, NotN, NotN, NotN, NotN, NotN,
// 0x20 (0x2D is '-', 0x2E is '.')
    NotN, NotN, NotN, NotN, NotN, NotN, NotN, NotN,
    NotN, NotN, NotN, NotN, NotN, NtBg, NtBg, NotN,
// 0x30 (0x30..0x39 are '0'..'9', 0x3A is ':')
    NtBg, NtBg, NtBg, NtBg, NtBg, NtBg, NtBg, NtBg,
    NtBg, NtBg, Begi, NotN, NotN, NotN, NotN, NotN,
// 0x40 (0x41..0x5A are 'A'..'Z')
    NotN, Begi, Begi, Begi, Begi, Begi, Begi, Begi,
    Begi, Begi, Begi, Begi, Begi, Begi, Begi, Begi,
// 0x50 (0x5F is '_')
    Begi, Begi, Begi, Begi, Begi, Begi, Begi, Begi,
    Begi, Begi, Begi, NotN, NotN, NotN, NotN, Begi,
// 0x60 (0x61..0x7A are 'a'..'z')
    NotN, Begi, Begi, Begi, Begi, Begi, Begi, Begi,
    Begi, Begi, Begi, Begi, Begi, Begi, Begi, Begi,
// 0x70
    Begi, Begi, Begi, Begi, Begi, Begi, Begi, Begi,
    Begi, Begi, Begi, NotN, NotN, NotN, NotN, NotN
};

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 2890, as local:qxml.cpp:fastDetermineNameChar
static inline NameChar fastDetermineNameChar(QChar ch)
{
    ushort uc = ch.unicode();
    if (!(uc & ~0x7f)) // uc < 128
        return (NameChar)nameCharTable[uc];

    QChar::Category cat = ch.category();
    // ### some these categories might be slightly wrong
    if ((cat >= QChar::Letter_Uppercase && cat <= QChar::Letter_Other)
        || cat == QChar::Number_Letter)
        return NameBeginning;
    if ((cat >= QChar::Number_DecimalDigit && cat <= QChar::Number_Other)
                || (cat >= QChar::Mark_NonSpacing && cat <= QChar::Mark_Enclosing))
        return NameNotBeginning;
    return NotName;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 2907, as local:qxml.cpp:determineNameChar
static NameChar determineNameChar(QChar ch)
{
    return fastDetermineNameChar(ch);
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7649, as _ZN23QXmlSimpleReaderPrivate13unexpectedEofEMS_FbvEi
inline void QXmlSimpleReaderPrivate::unexpectedEof(ParseFunction where, int state)
{
    if (parseStack == nullptr) {
        reportParseError(QLatin1String(XMLERR_UNEXPECTEDEOF));
    } else {
        if (c == QXmlInputSource::EndOfDocument) {
            reportParseError(QLatin1String(XMLERR_UNEXPECTEDEOF));
        } else {
            pushParseState(where, state);
        }
    }
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7683, as _ZN23QXmlSimpleReaderPrivate14pushParseStateEMS_FbvEi
inline void QXmlSimpleReaderPrivate::pushParseState(ParseFunction function, int state)
{
    QXmlSimpleReaderPrivate::ParseState ps;
    ps.function = function;
    ps.state = state;
    parseStack->push(ps);
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 2480, as _ZN23QXmlSimpleReaderPrivate19resumeSuspendedCallEv
inline bool QXmlSimpleReaderPrivate::resumeSuspendedCall()
{
    if (!parseStack->isEmpty()) {
        ParseFunction function = parseStack->top().function;
        if (function == &QXmlSimpleReaderPrivate::eat_ws) {
            parseStack->pop();
#if defined(QT_QXML_DEBUG)
            qDebug("QXmlSimpleReader: eat_ws (cont)");
#endif
        }
        return (this->*function)();
    }
    return true; // nothing to execute
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7554, as _ZN23QXmlSimpleReaderPrivate6eat_wsEv
inline bool QXmlSimpleReaderPrivate::eat_ws()
{
    while (!atEnd()) {
        if (!is_S(c)) {
            return true;
        }
        next();
    }
    if (parseStack != nullptr) {
        unexpectedEof(&QXmlSimpleReaderPrivate::eat_ws, 0);
        return false;
    }
    return true;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7569, as _ZN23QXmlSimpleReaderPrivate11next_eat_wsEv
inline bool QXmlSimpleReaderPrivate::next_eat_ws()
{
    next();
    return eat_ws();
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 3262, as _ZN23QXmlSimpleReaderPrivate20parseBeginOrContinueEib
inline bool QXmlSimpleReaderPrivate::parseBeginOrContinue(int state, bool incremental)
{
    bool atEndOrig = atEnd();

    if (state==0) {
        if (!parseProlog()) {
            if (incremental && error.isNull()) {
                pushParseState(nullptr, 0);
                return true;
            } else {
                clear(tags);
                return false;
            }
        }
        state = 1;
    }
    if (state==1) {
        if (!parseElement()) {
            if (incremental && error.isNull()) {
                pushParseState(nullptr, 1);
                return true;
            } else {
                clear(tags);
                return false;
            }
        }
        state = 2;
    }
    // parse Misc*
    while (!atEnd()) {
        if (!parseMisc()) {
            if (incremental && error.isNull()) {
                pushParseState(nullptr, 2);
                return true;
            } else {
                clear(tags);
                return false;
            }
        }
    }
    if (!atEndOrig && incremental) {
        // we parsed something at all, so be prepared to come back later
        pushParseState(nullptr, 2);
        return true;
    }
    // is stack empty?
    if (!tags.empty() && !error.isNull()) {
        reportParseError(QLatin1String(XMLERR_UNEXPECTEDEOF));
        clear(tags);
        return false;
    }
    // call the handler
    if (contentHnd) {
        delete parseStack;
        parseStack = nullptr;
        if (!contentHnd->endDocument()) {
            reportParseError(contentHnd->errorString());
            return false;
        }
    }
    return true;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 3333, as _ZN23QXmlSimpleReaderPrivate17parseNestedFramesENS_9FrameTypeE
inline bool QXmlSimpleReaderPrivate::parseNestedFrames(FrameType outermost)
{
    QVarLengthArray<FrameState, 16> frames;

    const auto frameTypeToFunc = [](FrameType t) -> ParseFunction {
        switch (t) {
        case FrameType::Element:
            return &QXmlSimpleReaderPrivate::parseElement;
        case FrameType::Content:
            return &QXmlSimpleReaderPrivate::parseContent;
        case FrameType::ChoiceSeq:
            return &QXmlSimpleReaderPrivate::parseChoiceSeq;
        }
        Q_UNREACHABLE_RETURN(nullptr);
    };

    // Suspends frames[0..last], innermost first, so the outermost ends up on
    // top of parseStack.
    const auto suspendFrames = [&frames, &frameTypeToFunc, this](qsizetype last) {
        for (qsizetype i = last; i >= 0; --i)
            parseFailed(frameTypeToFunc(frames[i].frame), frames[i].state);
    };

    const auto enterFrame = [this, &frames](FrameType t) {
        if (t == FrameType::Content)
            contentCharDataRead = false;
        frames.append({t, ItemInitState});
    };

    if (parseStack == nullptr || parseStack->isEmpty()) {
        enterFrame(outermost);
    } else {
        // Continuing an incremental parse: parseStack holds the state of this
        // frame, then the states of the frames that were nested inside it,
        // outermost first, and finally the function that ran out of data.
        Q_ASSERT(parseStack->top().function == frameTypeToFunc(outermost));
        frames.append({outermost, parseStack->pop().state});
        while (!parseStack->isEmpty()) {
            const ParseFunction func = parseStack->top().function;
            if (func == &QXmlSimpleReaderPrivate::parseElement)
                frames.append({FrameType::Element, parseStack->pop().state});
            else if (func == &QXmlSimpleReaderPrivate::parseContent)
                frames.append({FrameType::Content, parseStack->pop().state});
            else if (func == &QXmlSimpleReaderPrivate::parseChoiceSeq)
                frames.append({FrameType::ChoiceSeq, parseStack->pop().state});
            else
                break;
        }
        // Now all the potentially recursing calls are added to frames
#if defined(QT_QXML_DEBUG)
        qDebug("QXmlSimpleReader: parseNestedFrames (cont) with %lld frames",
               qlonglong(frames.size()));
#endif
        if (!resumeSuspendedCall()) {
            suspendFrames(frames.size() - 1);
            return false;
        }
    }

    const auto stepFrame = [this](FrameState &innermost) {
        switch (innermost.frame) {
        case FrameType::Content:
            return parseContentFrame(innermost.state);
        case FrameType::Element:
            return parseElementFrame(innermost.state);
        case FrameType::ChoiceSeq:
            return parseChoiceSeqFrame(innermost.state);
        }
        Q_UNREACHABLE_RETURN(FrameParseResult::Failed);
    };

    while (true) {
        switch (stepFrame(frames.back())) {
        case FrameParseResult::EnterContent:
            enterFrame(FrameType::Content);
            break;
        case FrameParseResult::EnterElement:
            enterFrame(FrameType::Element);
            break;
        case FrameParseResult::EnterChoiceSeq:
            enterFrame(FrameType::ChoiceSeq);
            break;
        case FrameParseResult::Done:
            frames.removeLast();
            if (frames.isEmpty())
                return true;
            break;
        case FrameParseResult::Failed:
            // The innermost frame either ran out of data while parsing
            // incrementally, in which case it has saved its own state
            // already and only the frames around it still need to save
            // theirs, or it reported a parse error, in which case no state
            // is saved at all.
            suspendFrames(frames.size() - 2);
            return false;
        }
    }
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 3695, as _ZN23QXmlSimpleReaderPrivate17parseElementFrameERi
inline QXmlSimpleReaderPrivate::FrameParseResult QXmlSimpleReaderPrivate::parseElementFrame(int &state)
{
    const int Init             =  0;
    const int ReadName         =  1;
    const int Ws1              =  2;
    const int STagEnd          =  3;
    const int STagEnd2         =  4;
    const int ETagBegin        =  5;
    const int ETagBegin2       =  6;
    const int Ws2              =  7;
    const int EmptyTag         =  8;
    const int Attrib           =  9;
    const int AttribPro        = 10; // like Attrib, but processAttribute was already called
    const int Ws3              = 11;
    const int Done             = 12;

    const int InpWs            = 0; // whitespace
    const int InpNameBe        = 1; // NameBeginning
    const int InpGt            = 2; // >
    const int InpSlash         = 3; // /
    const int InpUnknown       = 4;

    static const int table[12][5] = {
     /*  InpWs      InpNameBe    InpGt        InpSlash     InpUnknown */
        { -1,        ReadName,    -1,          -1,          -1        }, // Init
        { Ws1,       Attrib,      STagEnd,     EmptyTag,    -1        }, // ReadName
        { -1,        Attrib,      STagEnd,     EmptyTag,    -1        }, // Ws1
        { STagEnd2,  STagEnd2,    STagEnd2,    STagEnd2,    STagEnd2  }, // STagEnd
        { -1,        -1,          -1,          ETagBegin,   -1        }, // STagEnd2
        { -1,        ETagBegin2,  -1,          -1,          -1        }, // ETagBegin
        { Ws2,       -1,          Done,        -1,          -1        }, // ETagBegin2
        { -1,        -1,          Done,        -1,          -1        }, // Ws2
        { -1,        -1,          Done,        -1,          -1        }, // EmptyTag
        { Ws3,       Attrib,      STagEnd,     EmptyTag,    -1        }, // Attrib
        { Ws3,       Attrib,      STagEnd,     EmptyTag,    -1        }, // AttribPro
        { -1,        Attrib,      STagEnd,     EmptyTag,    -1        }  // Ws3
    };
    static_assert(Init == ItemInitState);
    int input;

    for (;;) {
        switch (state) {
            case ReadName:
                // store it on the stack
                tags.push(name());
                // empty the attributes
                attList.clear();
                if (useNamespaces)
                    namespaceSupport.pushContext();
                break;
            case ETagBegin2:
                if (!processElementETagBegin2())
                    return FrameParseResult::Failed;
                break;
            case Attrib:
                if (!processElementAttribute())
                    return FrameParseResult::Failed;
                state = AttribPro;
                break;
            case Done:
                return FrameParseResult::Done;
            case -1:
                reportParseError(QLatin1String(XMLERR_ERRORPARSINGELEMENT));
                return FrameParseResult::Failed;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseElement, state);
            return FrameParseResult::Failed;
        }
        if (fastDetermineNameChar(c) == NameBeginning) {
            input = InpNameBe;
        } else if (c == QLatin1Char('>')) {
            input = InpGt;
        } else if (is_S(c)) {
            input = InpWs;
        } else if (c == QLatin1Char('/')) {
            input = InpSlash;
        } else {
            input = InpUnknown;
        }
        state = table[state][input];

        switch (state) {
            case ReadName:
                parseName_useRef = false;
                if (!parseName()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseElement, state);
                    return FrameParseResult::Failed;
                }
                break;
            case Ws1:
            case Ws2:
            case Ws3:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseElement, state);
                    return FrameParseResult::Failed;
                }
                break;
            case STagEnd:
                // call the handler
                if (contentHnd) {
                    if (useNamespaces) {
                        QString uri, lname;
                        namespaceSupport.processName(tags.top(), false, uri, lname);
                        if (!contentHnd->startElement(uri, lname, tags.top(), attList)) {
                            reportParseError(contentHnd->errorString());
                            return FrameParseResult::Failed;
                        }
                    } else {
                        if (!contentHnd->startElement(QString(), QString(), tags.top(), attList)) {
                            reportParseError(contentHnd->errorString());
                            return FrameParseResult::Failed;
                        }
                    }
                }
                next();
                break;
            case STagEnd2:
                // the content of this element follows
                return FrameParseResult::EnterContent;
            case ETagBegin:
                next();
                break;
            case ETagBegin2:
                // get the name of the tag
                parseName_useRef = false;
                if (!parseName()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseElement, state);
                    return FrameParseResult::Failed;
                }
                break;
            case EmptyTag:
                if (tags.empty()) {
                    reportParseError(QLatin1String(XMLERR_TAGMISMATCH));
                    return FrameParseResult::Failed;
                }
                if (!processElementEmptyTag())
                    return FrameParseResult::Failed;
                next();
                break;
            case Attrib:
            case AttribPro:
                // get name and value of attribute
                if (!parseAttribute()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseElement, state);
                    return FrameParseResult::Failed;
                }
                break;
            case Done:
                next();
                break;
        }
    }
    return FrameParseResult::Failed;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 4019, as _ZN23QXmlSimpleReaderPrivate17parseContentFrameERi
inline QXmlSimpleReaderPrivate::FrameParseResult QXmlSimpleReaderPrivate::parseContentFrame(int &state)
{
    const signed char Init             =  0;
    const signed char ChD              =  1; // CharData
    const signed char ChD1             =  2; // CharData help state
    const signed char ChD2             =  3; // CharData help state
    const signed char Ref              =  4; // Reference
    const signed char Lt               =  5; // '<' read
    const signed char PInstr           =  6; // PI
    const signed char PInstrR          =  7; // same as PInstr, but already reported
    const signed char Elem             =  8; // Element
    const signed char Em               =  9; // '!' read
    const signed char Com              = 10; // Comment
    const signed char ComR             = 11; // same as Com, but already reported
    const signed char CDS              = 12; // CDSect
    const signed char CDS1             = 13; // read a CDSect
    const signed char CDS2             = 14; // read a CDSect (help state)
    const signed char CDS3             = 15; // read a CDSect (help state)
    const signed char Done             = 16; // finished reading content

    const signed char InpLt            = 0; // <
    const signed char InpGt            = 1; // >
    const signed char InpSlash         = 2; // /
    const signed char InpQMark         = 3; // ?
    const signed char InpEMark         = 4; // !
    const signed char InpAmp           = 5; // &
    const signed char InpDash          = 6; // -
    const signed char InpOpenB         = 7; // [
    const signed char InpCloseB        = 8; //]
    const signed char InpUnknown       = 9;

    static const signed char mapCLT2FSMChar[] = {
        InpUnknown, // white space
        InpUnknown, // %
        InpAmp,     // &
        InpGt,      // >
        InpLt,      // <
        InpSlash,   // /
        InpQMark,   // ?
        InpEMark,   // !
        InpDash,    // -
        InpCloseB,  //]
        InpOpenB,   // [
        InpUnknown, // =
        InpUnknown, // "
        InpUnknown, // '
        InpUnknown  // unknown
    };

    static const signed char table[16][10] = {
     /*  InpLt  InpGt  InpSlash  InpQMark  InpEMark  InpAmp  InpDash  InpOpenB  InpCloseB  InpUnknown */
        { Lt,    ChD,   ChD,      ChD,      ChD,      Ref,    ChD,     ChD,      ChD1,      ChD  }, // Init
        { Lt,    ChD,   ChD,      ChD,      ChD,      Ref,    ChD,     ChD,      ChD1,      ChD  }, // ChD
        { Lt,    ChD,   ChD,      ChD,      ChD,      Ref,    ChD,     ChD,      ChD2,      ChD  }, // ChD1
        { Lt,    -1,    ChD,      ChD,      ChD,      Ref,    ChD,     ChD,      ChD2,      ChD  }, // ChD2
        { Lt,    ChD,   ChD,      ChD,      ChD,      Ref,    ChD,     ChD,      ChD,       ChD  }, // Ref (same as Init)
        { -1,    -1,    Done,     PInstr,   Em,       -1,     -1,      -1,       -1,        Elem }, // Lt
        { Lt,    ChD,   ChD,      ChD,      ChD,      Ref,    ChD,     ChD,      ChD,       ChD  }, // PInstr (same as Init)
        { Lt,    ChD,   ChD,      ChD,      ChD,      Ref,    ChD,     ChD,      ChD,       ChD  }, // PInstrR
        { Lt,    ChD,   ChD,      ChD,      ChD,      Ref,    ChD,     ChD,      ChD,       ChD  }, // Elem (same as Init)
        { -1,    -1,    -1,       -1,       -1,       -1,     Com,     CDS,      -1,        -1   }, // Em
        { Lt,    ChD,   ChD,      ChD,      ChD,      Ref,    ChD,     ChD,      ChD,       ChD  }, // Com (same as Init)
        { Lt,    ChD,   ChD,      ChD,      ChD,      Ref,    ChD,     ChD,      ChD,       ChD  }, // ComR
        { CDS1,  CDS1,  CDS1,     CDS1,     CDS1,     CDS1,   CDS1,    CDS1,     CDS2,      CDS1 }, // CDS
        { CDS1,  CDS1,  CDS1,     CDS1,     CDS1,     CDS1,   CDS1,    CDS1,     CDS2,      CDS1 }, // CDS1
        { CDS1,  CDS1,  CDS1,     CDS1,     CDS1,     CDS1,   CDS1,    CDS1,     CDS3,      CDS1 }, // CDS2
        { CDS1,  Init,  CDS1,     CDS1,     CDS1,     CDS1,   CDS1,    CDS1,     CDS3,      CDS1 }  // CDS3
    };
    static_assert(Init == ItemInitState);
    signed char input;

    for (;;) {
        switch (state) {
            case Ref:
                if (!contentCharDataRead)
                    contentCharDataRead = parseReference_charDataRead;
                break;
            case PInstr:
                if (contentHnd) {
                    if (!contentHnd->processingInstruction(name(),string())) {
                        reportParseError(contentHnd->errorString());
                        return FrameParseResult::Failed;
                    }
                }
                state = PInstrR;
                break;
            case Com:
                if (lexicalHnd) {
                    if (!lexicalHnd->comment(string())) {
                        reportParseError(lexicalHnd->errorString());
                        return FrameParseResult::Failed;
                    }
                }
                state = ComR;
                break;
            case CDS:
                stringClear();
                break;
            case CDS2:
                if (!atEnd() && c != QLatin1Char(']'))
                    stringAddC(QLatin1Char(']'));
                break;
            case CDS3:
                // test if this skipping was legal
                if (!atEnd()) {
                    if (c == QLatin1Char('>')) {
                        // the end of the CDSect
                        if (lexicalHnd) {
                            if (!lexicalHnd->startCDATA()) {
                                reportParseError(lexicalHnd->errorString());
                                return FrameParseResult::Failed;
                            }
                        }
                        if (contentHnd) {
                            if (!contentHnd->characters(string())) {
                                reportParseError(contentHnd->errorString());
                                return FrameParseResult::Failed;
                            }
                        }
                        if (lexicalHnd) {
                            if (!lexicalHnd->endCDATA()) {
                                reportParseError(lexicalHnd->errorString());
                                return FrameParseResult::Failed;
                            }
                        }
                    } else if (c == QLatin1Char(']')) {
                        // three or more ']'
                        stringAddC(QLatin1Char(']'));
                    } else {
                        // after ']]' comes another character
                        stringAddC(QLatin1Char(']'));
                        stringAddC(QLatin1Char(']'));
                    }
                }
                break;
            case Done:
                // call the handler for CharData
                if (contentHnd) {
                    if (contentCharDataRead) {
                        if (reportWhitespaceCharData || !string().simplified().isEmpty()) {
                            if (!contentHnd->characters(string())) {
                                reportParseError(contentHnd->errorString());
                                return FrameParseResult::Failed;
                            }
                        }
                    }
                }
                // Done
                return FrameParseResult::Done;
            case -1:
                // Error
                reportParseError(QLatin1String(XMLERR_ERRORPARSINGCONTENT));
                return FrameParseResult::Failed;
        }

        // get input (use lookup-table instead of nested ifs for performance
        // reasons)
        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseContent, state);
            return FrameParseResult::Failed;
        }
        if (c.row()) {
            input = InpUnknown;
        } else {
            input = mapCLT2FSMChar[charLookupTable[c.cell()]];
        }
        state = table[state][input];

        switch (state) {
            case Init:
                // skip the ending '>' of a CDATASection
                next();
                break;
            case ChD:
                // on first call: clear string
                if (!contentCharDataRead) {
                    contentCharDataRead = true;
                    stringClear();
                }
                stringAddC();
                if (reportEntities) {
                    if (!reportEndEntities())
                        return FrameParseResult::Failed;
                }
                next();
                break;
            case ChD1:
                // on first call: clear string
                if (!contentCharDataRead) {
                    contentCharDataRead = true;
                    stringClear();
                }
                stringAddC();
                if (reportEntities) {
                    if (!reportEndEntities())
                        return FrameParseResult::Failed;
                }
                next();
                break;
            case ChD2:
                stringAddC();
                if (reportEntities) {
                    if (!reportEndEntities())
                        return FrameParseResult::Failed;
                }
                next();
                break;
            case Ref:
                if (!contentCharDataRead) {
                    // reference may be CharData; so clear string to be safe
                    stringClear();
                    parseReference_context = InContent;
                    if (!parseReference()) {
                        parseFailed(&QXmlSimpleReaderPrivate::parseContent, state);
                        return FrameParseResult::Failed;
                    }
                } else {
                    if (reportEntities) {
                        // report character data in chunks
                        if (contentHnd) {
                            if (reportWhitespaceCharData || !string().simplified().isEmpty()) {
                                if (!contentHnd->characters(string())) {
                                    reportParseError(contentHnd->errorString());
                                    return FrameParseResult::Failed;
                                }
                            }
                        }
                        stringClear();
                    }
                    parseReference_context = InContent;
                    if (!parseReference()) {
                        parseFailed(&QXmlSimpleReaderPrivate::parseContent, state);
                        return FrameParseResult::Failed;
                    }
                }
                break;
            case Lt:
                // call the handler for CharData
                if (contentHnd) {
                    if (contentCharDataRead) {
                        if (reportWhitespaceCharData || !string().simplified().isEmpty()) {
                            if (!contentHnd->characters(string())) {
                                reportParseError(contentHnd->errorString());
                                return FrameParseResult::Failed;
                            }
                        }
                    }
                }
                contentCharDataRead = false;
                next();
                break;
            case PInstr:
            case PInstrR:
                parsePI_xmldecl = false;
                if (!parsePI()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseContent, state);
                    return FrameParseResult::Failed;
                }
                break;
            case Elem:
                // a child element follows
                return FrameParseResult::EnterElement;
            case Em:
                next();
                break;
            case Com:
            case ComR:
                if (!parseComment()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseContent, state);
                    return FrameParseResult::Failed;
                }
                break;
            case CDS:
                parseString_s = QLatin1String("[CDATA[");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseContent, state);
                    return FrameParseResult::Failed;
                }
                break;
            case CDS1:
                stringAddC();
                next();
                break;
            case CDS2:
                // skip ']'
                next();
                break;
            case CDS3:
                // skip ']'...
                next();
                break;
        }
    }
    return FrameParseResult::Failed;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 3512, as _ZN23QXmlSimpleReaderPrivate11parsePrologEv
inline bool QXmlSimpleReaderPrivate::parseProlog()
{
    const signed char Init             = 0;
    const signed char EatWS            = 1; // eat white spaces
    const signed char Lt               = 2; // '<' read
    const signed char Em               = 3; // '!' read
    const signed char DocType          = 4; // read doctype
    const signed char Comment          = 5; // read comment
    const signed char CommentR         = 6; // same as Comment, but already reported
    const signed char PInstr           = 7; // read PI
    const signed char PInstrR          = 8; // same as PInstr, but already reported
    const signed char Done             = 9;

    const signed char InpWs            = 0;
    const signed char InpLt            = 1; // <
    const signed char InpQm            = 2; // ?
    const signed char InpEm            = 3; // !
    const signed char InpD             = 4; // D
    const signed char InpDash          = 5; // -
    const signed char InpUnknown       = 6;

    static const signed char table[9][7] = {
     /*  InpWs   InpLt  InpQm  InpEm  InpD      InpDash  InpUnknown */
        { EatWS,  Lt,    -1,    -1,    -1,       -1,       -1      }, // Init
        { -1,     Lt,    -1,    -1,    -1,       -1,       -1      }, // EatWS
        { -1,     -1,    PInstr,Em,    Done,     -1,       Done    }, // Lt
        { -1,     -1,    -1,    -1,    DocType,  Comment,  -1      }, // Em
        { EatWS,  Lt,    -1,    -1,    -1,       -1,       -1      }, // DocType
        { EatWS,  Lt,    -1,    -1,    -1,       -1,       -1      }, // Comment
        { EatWS,  Lt,    -1,    -1,    -1,       -1,       -1      }, // CommentR
        { EatWS,  Lt,    -1,    -1,    -1,       -1,       -1      }, // PInstr
        { EatWS,  Lt,    -1,    -1,    -1,       -1,       -1      }  // PInstrR
    };
    static_assert(Init == ItemInitState);
    signed char input;

    if (parseStack == nullptr|| parseStack->isEmpty()) {
        xmldecl_possible = true;
        doctype_read = false;
    }

    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parseProlog);
    if (state < Init)
        return false;

    for (;;) {
        switch (state) {
            case DocType:
                if (doctype_read) {
                    reportParseError(QLatin1String(XMLERR_MORETHANONEDOCTYPE));
                    return false;
                } else {
                    doctype_read = false;
                }
                break;
            case Comment:
                if (lexicalHnd) {
                    if (!lexicalHnd->comment(string())) {
                        reportParseError(lexicalHnd->errorString());
                        return false;
                    }
                }
                state = CommentR;
                break;
            case PInstr:
                // call the handler
                if (contentHnd) {
                    if (xmldecl_possible && !xmlVersion.isEmpty()) {
                        QString value(QLatin1String("version='"));
                        value += xmlVersion;
                        value += QLatin1Char('\'');
                        if (!encoding.isEmpty()) {
                            value += QLatin1String(" encoding='");
                            value += encoding;
                            value += QLatin1Char('\'');
                        }
                        if (standalone == QXmlSimpleReaderPrivate::Yes) {
                            value += QLatin1String(" standalone='yes'");
                        } else if (standalone == QXmlSimpleReaderPrivate::No) {
                            value += QLatin1String(" standalone='no'");
                        }
                        if (!contentHnd->processingInstruction(QLatin1String("xml"), value)) {
                            reportParseError(contentHnd->errorString());
                            return false;
                        }
                    } else {
                        if (!contentHnd->processingInstruction(name(), string())) {
                            reportParseError(contentHnd->errorString());
                            return false;
                        }
                    }
                }
                // XML declaration only on first position possible
                xmldecl_possible = false;
                state = PInstrR;
                break;
            case Done:
                return true;
            case -1:
                reportParseError(QLatin1String(XMLERR_ERRORPARSINGELEMENT));
                return false;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseProlog, state);
            return false;
        }
        if (is_S(c)) {
            input = InpWs;
        } else if (c == QLatin1Char('<')) {
            input = InpLt;
        } else if (c == QLatin1Char('?')) {
            input = InpQm;
        } else if (c == QLatin1Char('!')) {
            input = InpEm;
        } else if (c == QLatin1Char('D')) {
            input = InpD;
        } else if (c == QLatin1Char('-')) {
            input = InpDash;
        } else {
            input = InpUnknown;
        }
        state = table[state][input];

        switch (state) {
            case EatWS:
                // XML declaration only on first position possible
                xmldecl_possible = false;
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseProlog, state);
                    return false;
                }
                break;
            case Lt:
                next();
                break;
            case Em:
                // XML declaration only on first position possible
                xmldecl_possible = false;
                next();
                break;
            case DocType:
                if (!parseDoctype()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseProlog, state);
                    return false;
                }
                break;
            case Comment:
            case CommentR:
                if (!parseComment()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseProlog, state);
                    return false;
                }
                break;
            case PInstr:
            case PInstrR:
                parsePI_xmldecl = xmldecl_possible;
                if (!parsePI()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseProlog, state);
                    return false;
                }
                break;
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 3684, as _ZN23QXmlSimpleReaderPrivate12parseElementEv
inline bool QXmlSimpleReaderPrivate::parseElement()
{
    return parseNestedFrames(FrameType::Element);
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 3915, as _ZN23QXmlSimpleReaderPrivate24processElementETagBegin2Ev
inline bool QXmlSimpleReaderPrivate::processElementETagBegin2()
{
    const QString &name = QXmlSimpleReaderPrivate::name();

    // pop the stack and compare it with the name
    const bool nameIsTagsTop = tags.top() == name;
    tags.pop();
    if (!nameIsTagsTop) {
        reportParseError(QLatin1String(XMLERR_TAGMISMATCH));
        return false;
    }
    // call the handler
    if (contentHnd) {
        QString uri, lname;

        if (useNamespaces)
            namespaceSupport.processName(name, false, uri, lname);
        if (!contentHnd->endElement(uri, lname, name)) {
            reportParseError(contentHnd->errorString());
            return false;
        }
    }
    if (useNamespaces) {
        NamespaceMap prefixesBefore, prefixesAfter;
        if (contentHnd)
            prefixesBefore = namespaceSupport.d->ns;

        namespaceSupport.popContext();
        // call the handler for prefix mapping
        if (contentHnd) {
            prefixesAfter = namespaceSupport.d->ns;
            if (prefixesBefore.size() != prefixesAfter.size()) {
                for (NamespaceMap::const_iterator it = prefixesBefore.constBegin(); it != prefixesBefore.constEnd(); ++it) {
                    if (!it.key().isEmpty() && !prefixesAfter.contains(it.key())) {
                        if (!contentHnd->endPrefixMapping(it.key())) {
                            reportParseError(contentHnd->errorString());
                            return false;
                        }
                    }
                }
            }
        }
    }
    return true;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 4343, as _ZN23QXmlSimpleReaderPrivate9parseMiscEv
inline bool QXmlSimpleReaderPrivate::parseMisc()
{
    const signed char Init             = 0;
    const signed char Lt               = 1; // '<' was read
    const signed char Comment          = 2; // read comment
    const signed char eatWS            = 3; // eat whitespaces
    const signed char PInstr           = 4; // read PI
    const signed char Comment2         = 5; // read comment

    const signed char InpWs            = 0; // S
    const signed char InpLt            = 1; // <
    const signed char InpQm            = 2; // ?
    const signed char InpEm            = 3; // !
    const signed char InpUnknown       = 4;

    static const signed char table[3][5] = {
     /*  InpWs   InpLt  InpQm  InpEm     InpUnknown */
        { eatWS,  Lt,    -1,    -1,       -1        }, // Init
        { -1,     -1,    PInstr,Comment,  -1        }, // Lt
        { -1,     -1,    -1,    -1,       Comment2  }  // Comment
    };
    static_assert(Init == ItemInitState);
    signed char input;

    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parseMisc);
    if (state < Init)
        return false;

    for (;;) {
        switch (state) {
            case eatWS:
                return true;
            case PInstr:
                if (contentHnd) {
                    if (!contentHnd->processingInstruction(name(),string())) {
                        reportParseError(contentHnd->errorString());
                        return false;
                    }
                }
                return true;
            case Comment2:
                if (lexicalHnd) {
                    if (!lexicalHnd->comment(string())) {
                        reportParseError(lexicalHnd->errorString());
                        return false;
                    }
                }
                return true;
            case -1:
                // Error
                reportParseError(QLatin1String(XMLERR_UNEXPECTEDCHARACTER));
                return false;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseMisc, state);
            return false;
        }
        if (is_S(c)) {
            input = InpWs;
        } else if (c == QLatin1Char('<')) {
            input = InpLt;
        } else if (c == QLatin1Char('?')) {
            input = InpQm;
        } else if (c == QLatin1Char('!')) {
            input = InpEm;
        } else {
            input = InpUnknown;
        }
        state = table[state][input];

        switch (state) {
            case eatWS:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseMisc, state);
                    return false;
                }
                break;
            case Lt:
                next();
                break;
            case PInstr:
                parsePI_xmldecl = false;
                if (!parsePI()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseMisc, state);
                    return false;
                }
                break;
            case Comment:
                next();
                break;
            case Comment2:
                if (!parseComment()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseMisc, state);
                    return false;
                }
                break;
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 4008, as _ZN23QXmlSimpleReaderPrivate12parseContentEv
inline bool QXmlSimpleReaderPrivate::parseContent()
{
    return parseNestedFrames(FrameType::Content);
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 4456, as _ZN23QXmlSimpleReaderPrivate7parsePIEv
inline bool QXmlSimpleReaderPrivate::parsePI()
{
    const signed char Init             =  0;
    const signed char QmI              =  1; // ? was read
    const signed char Name             =  2; // read Name
    const signed char XMLDecl          =  3; // read XMLDecl
    const signed char Ws1              =  4; // eat ws after "xml" of XMLDecl
    const signed char PInstr           =  5; // read PI
    const signed char Ws2              =  6; // eat ws after Name of PI
    const signed char Version          =  7; // read versionInfo
    const signed char Ws3              =  8; // eat ws after versionInfo
    const signed char EorSD            =  9; // read EDecl or SDDecl
    const signed char Ws4              = 10; // eat ws after EDecl or SDDecl
    const signed char SD               = 11; // read SDDecl
    const signed char Ws5              = 12; // eat ws after SDDecl
    const signed char ADone            = 13; // almost done
    const signed char Char             = 14; // Char was read
    const signed char Qm               = 15; // Qm was read
    const signed char Done             = 16; // finished reading content

    const signed char InpWs            = 0; // whitespace
    const signed char InpNameBe        = 1; // NameBeginning
    const signed char InpGt            = 2; // >
    const signed char InpQm            = 3; // ?
    const signed char InpUnknown       = 4;

    static const signed char table[16][5] = {
     /*  InpWs,  InpNameBe  InpGt  InpQm   InpUnknown  */
        { -1,     -1,        -1,    QmI,    -1     }, // Init
        { -1,     Name,      -1,    -1,     -1     }, // QmI
        { -1,     -1,        -1,    -1,     -1     }, // Name (this state is left not through input)
        { Ws1,    -1,        -1,    -1,     -1     }, // XMLDecl
        { -1,     Version,   -1,    -1,     -1     }, // Ws1
        { Ws2,    -1,        -1,    Qm,     -1     }, // PInstr
        { Char,   Char,      Char,  Qm,     Char   }, // Ws2
        { Ws3,    -1,        -1,    ADone,  -1     }, // Version
        { -1,     EorSD,     -1,    ADone,  -1     }, // Ws3
        { Ws4,    -1,        -1,    ADone,  -1     }, // EorSD
        { -1,     SD,        -1,    ADone,  -1     }, // Ws4
        { Ws5,    -1,        -1,    ADone,  -1     }, // SD
        { -1,     -1,        -1,    ADone,  -1     }, // Ws5
        { -1,     -1,        Done,  -1,     -1     }, // ADone
        { Char,   Char,      Char,  Qm,     Char   }, // Char
        { Char,   Char,      Done,  Qm,     Char   }, // Qm
    };
    static_assert(Init == ItemInitState);
    signed char input;

    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parsePI);
    if (state < Init)
        return false;

    for (;;) {
        switch (state) {
            case Name:
                // test what name was read and determine the next state
                // (not very beautiful, I admit)
                if (name().toLower() == QLatin1String("xml")) {
                    if (parsePI_xmldecl && name() == QLatin1String("xml")) {
                        state = XMLDecl;
                    } else {
                        reportParseError(QLatin1String(XMLERR_INVALIDNAMEFORPI));
                        return false;
                    }
                } else {
                    state = PInstr;
                    stringClear();
                }
                break;
            case Version:
                // get version (syntax like an attribute)
                if (name() != QLatin1String("version")) {
                    reportParseError(QLatin1String(XMLERR_VERSIONEXPECTED));
                    return false;
                }
                xmlVersion = string();
                break;
            case EorSD:
                // get the EDecl or SDDecl (syntax like an attribute)
                if (name() == QLatin1String("standalone")) {
                    if (string()== QLatin1String("yes")) {
                        standalone = QXmlSimpleReaderPrivate::Yes;
                    } else if (string() == QLatin1String("no")) {
                        standalone = QXmlSimpleReaderPrivate::No;
                    } else {
                        reportParseError(QLatin1String(XMLERR_WRONGVALUEFORSDECL));
                        return false;
                    }
                } else if (name() == QLatin1String("encoding")) {
                    encoding = string();
                } else {
                    reportParseError(QLatin1String(XMLERR_EDECLORSDDECLEXPECTED));
                    return false;
                }
                break;
            case SD:
                if (name() != QLatin1String("standalone")) {
                    reportParseError(QLatin1String(XMLERR_SDDECLEXPECTED));
                    return false;
                }
                if (string() == QLatin1String("yes")) {
                    standalone = QXmlSimpleReaderPrivate::Yes;
                } else if (string() == QLatin1String("no")) {
                    standalone = QXmlSimpleReaderPrivate::No;
                } else {
                    reportParseError(QLatin1String(XMLERR_WRONGVALUEFORSDECL));
                    return false;
                }
                break;
            case Qm:
                // test if the skipping was legal
                if (!atEnd() && c != QLatin1Char('>'))
                    stringAddC(QLatin1Char('?'));
                break;
            case Done:
                return true;
            case -1:
                // Error
                reportParseError(QLatin1String(XMLERR_UNEXPECTEDCHARACTER));
                return false;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parsePI, state);
            return false;
        }
        if (is_S(c)) {
            input = InpWs;
        } else if (determineNameChar(c) == NameBeginning) {
            input = InpNameBe;
        } else if (c == QLatin1Char('>')) {
            input = InpGt;
        } else if (c == QLatin1Char('?')) {
            input = InpQm;
        } else {
            input = InpUnknown;
        }
        state = table[state][input];

        switch (state) {
            case QmI:
                next();
                break;
            case Name:
                parseName_useRef = false;
                if (!parseName()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parsePI, state);
                    return false;
                }
                break;
            case Ws1:
            case Ws2:
            case Ws3:
            case Ws4:
            case Ws5:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parsePI, state);
                    return false;
                }
                break;
            case Version:
                if (!parseAttribute()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parsePI, state);
                    return false;
                }
                break;
            case EorSD:
                if (!parseAttribute()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parsePI, state);
                    return false;
                }
                break;
            case SD:
                // get the SDDecl (syntax like an attribute)
                if (standalone != QXmlSimpleReaderPrivate::Unknown) {
                    // already parsed the standalone declaration
                    reportParseError(QLatin1String(XMLERR_UNEXPECTEDCHARACTER));
                    return false;
                }
                if (!parseAttribute()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parsePI, state);
                    return false;
                }
                break;
            case ADone:
                next();
                break;
            case Char:
                stringAddC();
                next();
                break;
            case Qm:
                // skip the '?'
                next();
                break;
            case Done:
                next();
                break;
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 4668, as _ZN23QXmlSimpleReaderPrivate12parseDoctypeEv
inline bool QXmlSimpleReaderPrivate::parseDoctype()
{
    const signed char Init             =  0;
    const signed char Doctype          =  1; // read the doctype
    const signed char Ws1              =  2; // eat_ws
    const signed char Doctype2         =  3; // read the doctype, part 2
    const signed char Ws2              =  4; // eat_ws
    const signed char Sys              =  5; // read SYSTEM or PUBLIC
    const signed char Ws3              =  6; // eat_ws
    const signed char MP               =  7; // markupdecl or PEReference
    const signed char MPR              =  8; // same as MP, but already reported
    const signed char PER              =  9; // PERReference
    const signed char Mup              = 10; // markupdecl
    const signed char Ws4              = 11; // eat_ws
    const signed char MPE              = 12; // end of markupdecl or PEReference
    const signed char Done             = 13;

    const signed char InpWs            = 0;
    const signed char InpD             = 1; // 'D'
    const signed char InpS             = 2; // 'S' or 'P'
    const signed char InpOB            = 3; // [
    const signed char InpCB            = 4; //]
    const signed char InpPer           = 5; // %
    const signed char InpGt            = 6; // >
    const signed char InpUnknown       = 7;

    static const signed char table[13][8] = {
     /*  InpWs,  InpD       InpS       InpOB  InpCB  InpPer InpGt  InpUnknown */
        { -1,     Doctype,   -1,        -1,    -1,    -1,    -1,    -1        }, // Init
        { Ws1,    -1,        -1,        -1,    -1,    -1,    -1,    -1        }, // Doctype
        { -1,     Doctype2,  Doctype2,  -1,    -1,    -1,    -1,    Doctype2  }, // Ws1
        { Ws2,    -1,        Sys,       MP,    -1,    -1,    Done,  -1        }, // Doctype2
        { -1,     -1,        Sys,       MP,    -1,    -1,    Done,  -1        }, // Ws2
        { Ws3,    -1,        -1,        MP,    -1,    -1,    Done,  -1        }, // Sys
        { -1,     -1,        -1,        MP,    -1,    -1,    Done,  -1        }, // Ws3
        { -1,     -1,        -1,        -1,    MPE,   PER,   -1,    Mup       }, // MP
        { -1,     -1,        -1,        -1,    MPE,   PER,   -1,    Mup       }, // MPR
        { Ws4,    -1,        -1,        -1,    MPE,   PER,   -1,    Mup       }, // PER
        { Ws4,    -1,        -1,        -1,    MPE,   PER,   -1,    Mup       }, // Mup
        { -1,     -1,        -1,        -1,    MPE,   PER,   -1,    Mup       }, // Ws4
        { -1,     -1,        -1,        -1,    -1,    -1,    Done,  -1        }  // MPE
    };
    static_assert(Init == ItemInitState);
    signed char input;

    if (parseStack == nullptr || parseStack->isEmpty()) {
        startDTDwasReported = false;
        systemId.clear();
        publicId.clear();
    }

    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parseDoctype);
    if (state < Init)
        return false;

    for (;;) {
        switch (state) {
            case Doctype2:
                doctype = name();
                break;
            case MP:
                if (!startDTDwasReported && lexicalHnd ) {
                    startDTDwasReported = true;
                    if (!lexicalHnd->startDTD(doctype, publicId, systemId)) {
                        reportParseError(lexicalHnd->errorString());
                        return false;
                    }
                }
                state = MPR;
                break;
            case Done:
                return true;
            case -1:
                // Error
                reportParseError(QLatin1String(XMLERR_ERRORPARSINGDOCTYPE));
                return false;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseDoctype, state);
            return false;
        }
        if (is_S(c)) {
            input = InpWs;
        } else if (c == QLatin1Char('D')) {
            input = InpD;
        } else if (c == QLatin1Char('S')) {
            input = InpS;
        } else if (c == QLatin1Char('P')) {
            input = InpS;
        } else if (c == QLatin1Char('[')) {
            input = InpOB;
        } else if (c == QLatin1Char(']')) {
            input = InpCB;
        } else if (c == QLatin1Char('%')) {
            input = InpPer;
        } else if (c == QLatin1Char('>')) {
            input = InpGt;
        } else {
            input = InpUnknown;
        }
        state = table[state][input];

        switch (state) {
            case Doctype:
                parseString_s = QLatin1String("DOCTYPE");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseDoctype, state);
                    return false;
                }
                break;
            case Ws1:
            case Ws2:
            case Ws3:
            case Ws4:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseDoctype, state);
                    return false;
                }
                break;
            case Doctype2:
                parseName_useRef = false;
                if (!parseName()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseDoctype, state);
                    return false;
                }
                break;
            case Sys:
                parseExternalID_allowPublicID = false;
                if (!parseExternalID()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseDoctype, state);
                    return false;
                }
                thisPublicId = publicId;
                thisSystemId = systemId;
                break;
            case MP:
            case MPR:
                if (!next_eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseDoctype, state);
                    return false;
                }
                break;
            case PER:
                parsePEReference_context = InDTD;
                if (!parsePEReference()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseDoctype, state);
                    return false;
                }
                break;
            case Mup:
                if (dtdRecursionLimit > 0 && parameterEntities.size() > dtdRecursionLimit) {
                    reportParseError(QString::fromLatin1(
                        "DTD parsing exceeded recursion limit of %1.").arg(dtdRecursionLimit));
                    return false;
                }
                if (!parseMarkupdecl()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseDoctype, state);
                    return false;
                }
                break;
            case MPE:
                if (!next_eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseDoctype, state);
                    return false;
                }
                break;
            case Done:
                if (lexicalHnd) {
                    if (!startDTDwasReported) {
                        startDTDwasReported = true;
                        if (!lexicalHnd->startDTD(doctype, publicId, systemId)) {
                            reportParseError(lexicalHnd->errorString());
                            return false;
                        }
                    }
                    if (!lexicalHnd->endDTD()) {
                        reportParseError(lexicalHnd->errorString());
                        return false;
                    }
                }
                next();
                break;
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 6748, as _ZN23QXmlSimpleReaderPrivate12parseCommentEv
inline bool QXmlSimpleReaderPrivate::parseComment()
{
    const signed char Init             = 0;
    const signed char Dash1            = 1; // the first dash was read
    const signed char Dash2            = 2; // the second dash was read
    const signed char Com              = 3; // read comment
    const signed char Com2             = 4; // read comment (help state)
    const signed char ComE             = 5; // finished reading comment
    const signed char Done             = 6;

    const signed char InpDash          = 0; // -
    const signed char InpGt            = 1; // >
    const signed char InpUnknown       = 2;

    static const signed char table[6][3] = {
     /*  InpDash  InpGt  InpUnknown */
        { Dash1,   -1,    -1  }, // Init
        { Dash2,   -1,    -1  }, // Dash1
        { Com2,    Com,   Com }, // Dash2
        { Com2,    Com,   Com }, // Com
        { ComE,    Com,   Com }, // Com2
        { -1,      Done,  -1  }  // ComE
    };
    static_assert(Init == ItemInitState);
    signed char input;

    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parseComment);
    if (state < Init)
        return false;

    for (;;) {
        switch (state) {
            case Dash2:
                stringClear();
                break;
            case Com2:
                // if next character is not a dash than don't skip it
                if (!atEnd() && c != QLatin1Char('-'))
                    stringAddC(QLatin1Char('-'));
                break;
            case Done:
                return true;
            case -1:
                // Error
                reportParseError(QLatin1String(XMLERR_ERRORPARSINGCOMMENT));
                return false;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseComment, state);
            return false;
        }
        if (c == QLatin1Char('-')) {
            input = InpDash;
        } else if (c == QLatin1Char('>')) {
            input = InpGt;
        } else {
            input = InpUnknown;
        }
        state = table[state][input];

        switch (state) {
            case Dash1:
                next();
                break;
            case Dash2:
                next();
                break;
            case Com:
                stringAddC();
                next();
                break;
            case Com2:
                next();
                break;
            case ComE:
                next();
                break;
            case Done:
                next();
                break;
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 6934, as _ZN23QXmlSimpleReaderPrivate9parseNameEv
inline bool QXmlSimpleReaderPrivate::parseName()
{
    const int Init             = 0;
    const int Name1            = 1; // parse first character of the name
    const int Name             = 2; // parse name
    const int Done             = 3;

    static const int table[3][3] = {
     /*  InpNameBe  InpNameCh  InpUnknown */
        { Name1,     -1,        -1    }, // Init
        { Name,      Name,      Done  }, // Name1
        { Name,      Name,      Done  }  // Name
    };

    static_assert(Init == ItemInitState);
    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parseName);
    if (state < Init)
        return false;

    for (;;) {
        switch (state) {
            case Done:
                return true;
            case -1:
                // Error
                reportParseError(QLatin1String(XMLERR_LETTEREXPECTED));
                return false;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseName, state);
            return false;
        }

        // we can safely do the (int) cast thanks to the Q_ASSERTs earlier in this function
        state = table[state][(int)fastDetermineNameChar(c)];

        switch (state) {
            case Name1:
                if (parseName_useRef) {
                    refClear();
                    refAddC();
                } else {
                    nameClear();
                    nameAddC();
                }
                next();
                break;
            case Name:
                if (parseName_useRef) {
                    refAddC();
                } else {
                    nameAddC();
                }
                next();
                break;
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 6998, as _ZN23QXmlSimpleReaderPrivate12parseNmtokenEv
inline bool QXmlSimpleReaderPrivate::parseNmtoken()
{
    const signed char Init             = 0;
    const signed char NameF            = 1;
    const signed char Name             = 2;
    const signed char Done             = 3;

    const signed char InpNameCh        = 0; // NameChar without InpNameBe
    const signed char InpUnknown       = 1;

    static const signed char table[3][2] = {
     /*  InpNameCh  InpUnknown */
        { NameF,     -1    }, // Init
        { Name,      Done  }, // NameF
        { Name,      Done  }  // Name
    };
    static_assert(Init == ItemInitState);
    signed char input;

    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parseNmtoken);
    if (state < Init)
        return false;

    for (;;) {
        switch (state) {
            case Done:
                return true;
            case -1:
                // Error
                reportParseError(QLatin1String(XMLERR_LETTEREXPECTED));
                return false;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseNmtoken, state);
            return false;
        }
        if (determineNameChar(c) == NotName) {
            input = InpUnknown;
        } else {
            input = InpNameCh;
        }
        state = table[state][input];

        switch (state) {
            case NameF:
                nameClear();
                nameAddC();
                next();
                break;
            case Name:
                nameAddC();
                next();
                break;
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 6844, as _ZN23QXmlSimpleReaderPrivate14parseAttributeEv
inline bool QXmlSimpleReaderPrivate::parseAttribute()
{
    const int Init             = 0;
    const int PName            = 1; // parse name
    const int Ws               = 2; // eat ws
    const int Eq               = 3; // the '=' was read
    const int Quotes           = 4; // " or ' were read

    const int InpNameBe        = 0;
    const int InpEq            = 1; // =
    const int InpDq            = 2; // "
    const int InpSq            = 3; // '
    const int InpUnknown       = 4;

    static const int table[4][5] = {
     /*  InpNameBe  InpEq  InpDq    InpSq    InpUnknown */
        { PName,     -1,    -1,      -1,      -1    }, // Init
        { -1,        Eq,    -1,      -1,      Ws    }, // PName
        { -1,        Eq,    -1,      -1,      -1    }, // Ws
        { -1,        -1,    Quotes,  Quotes,  -1    }  // Eq
    };
    static_assert(Init == ItemInitState);
    int input;

    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parseAttribute);
    if (state < Init)
        return false;

    for (;;) {
        switch (state) {
            case Quotes:
                // Done
                return true;
            case -1:
                // Error
                reportParseError(QLatin1String(XMLERR_UNEXPECTEDCHARACTER));
                return false;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseAttribute, state);
            return false;
        }
        if (determineNameChar(c) == NameBeginning) {
            input = InpNameBe;
        } else if (c == QLatin1Char('=')) {
            input = InpEq;
        } else if (c == QLatin1Char('"')) {
            input = InpDq;
        } else if (c == QLatin1Char('\'')) {
            input = InpSq;
        } else {
            input = InpUnknown;
        }
        state = table[state][input];

        switch (state) {
            case PName:
                parseName_useRef = false;
                if (!parseName()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttribute, state);
                    return false;
                }
                break;
            case Ws:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttribute, state);
                    return false;
                }
                break;
            case Eq:
                if (!next_eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttribute, state);
                    return false;
                }
                break;
            case Quotes:
                if (!parseAttValue()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttribute, state);
                    return false;
                }
                break;
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7068, as _ZN23QXmlSimpleReaderPrivate14parseReferenceEv
inline bool QXmlSimpleReaderPrivate::parseReference()
{
    // temporary variables (only used in very local context, so they don't
    // interfere with incremental parsing)
    uint tmp;
    bool ok;

    const signed char Init             =  0;
    const signed char SRef             =  1; // start of a reference
    const signed char ChRef            =  2; // parse CharRef
    const signed char ChDec            =  3; // parse CharRef decimal
    const signed char ChHexS           =  4; // start CharRef hexadecimal
    const signed char ChHex            =  5; // parse CharRef hexadecimal
    const signed char Name             =  6; // parse name
    const signed char DoneD            =  7; // done CharRef decimal
    const signed char DoneH            =  8; // done CharRef hexadecimal
    const signed char DoneN            =  9; // done EntityRef

    const signed char InpAmp           = 0; // &
    const signed char InpSemi          = 1; // ;
    const signed char InpHash          = 2; // #
    const signed char InpX             = 3; // x
    const signed char InpNum           = 4; // 0-9
    const signed char InpHex           = 5; // a-f A-F
    const signed char InpUnknown       = 6;

    static const signed char table[8][7] = {
     /*  InpAmp  InpSemi  InpHash  InpX     InpNum  InpHex  InpUnknown */
        { SRef,   -1,      -1,      -1,      -1,     -1,     -1    }, // Init
        { -1,     -1,      ChRef,   Name,    Name,   Name,   Name  }, // SRef
        { -1,     -1,      -1,      ChHexS,  ChDec,  -1,     -1    }, // ChRef
        { -1,     DoneD,   -1,      -1,      ChDec,  -1,     -1    }, // ChDec
        { -1,     -1,      -1,      -1,      ChHex,  ChHex,  -1    }, // ChHexS
        { -1,     DoneH,   -1,      -1,      ChHex,  ChHex,  -1    }, // ChHex
        { -1,     DoneN,   -1,      -1,      -1,     -1,     -1    }  // Name
    };
    static_assert(Init == ItemInitState);
    signed char input;

    if (parseStack == nullptr || parseStack->isEmpty())
        parseReference_charDataRead = false;

    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parseReference);
    if (state < Init)
        return false;

    for (;;) {
        switch (state) {
            case DoneD:
                return true;
            case DoneH:
                return true;
            case DoneN:
                return true;
            case -1:
                // Error
                reportParseError(QLatin1String(XMLERR_ERRORPARSINGREFERENCE));
                return false;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseReference, state);
            return false;
        }
        if (c.row()) {
            input = InpUnknown;
        } else if (c.cell() == '&') {
            input = InpAmp;
        } else if (c.cell() == ';') {
            input = InpSemi;
        } else if (c.cell() == '#') {
            input = InpHash;
        } else if (c.cell() == 'x') {
            input = InpX;
        } else if ('0' <= c.cell() && c.cell() <= '9') {
            input = InpNum;
        } else if ('a' <= c.cell() && c.cell() <= 'f') {
            input = InpHex;
        } else if ('A' <= c.cell() && c.cell() <= 'F') {
            input = InpHex;
        } else {
            input = InpUnknown;
        }
        state = table[state][input];

        switch (state) {
            case SRef:
                refClear();
                next();
                break;
            case ChRef:
                next();
                break;
            case ChDec:
                refAddC();
                next();
                break;
            case ChHexS:
                next();
                break;
            case ChHex:
                refAddC();
                next();
                break;
            case Name:
                // read the name into the ref
                parseName_useRef = true;
                if (!parseName()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseReference, state);
                    return false;
                }
                break;
            case DoneD:
                tmp = ref().toUInt(&ok, 10);
                if (ok) {
                    if (tmp > 0xffff) {
                        stringAddC(QChar::highSurrogate(tmp));
                        stringAddC(QChar::lowSurrogate(tmp));
                    } else {
                        stringAddC(QChar(tmp));
                    }
                } else {
                    reportParseError(QLatin1String(XMLERR_ERRORPARSINGREFERENCE));
                    return false;
                }
                parseReference_charDataRead = true;
                next();
                break;
            case DoneH:
                tmp = ref().toUInt(&ok, 16);
                if (ok) {
                    if (tmp > 0xffff) {
                        stringAddC(QChar::highSurrogate(tmp));
                        stringAddC(QChar::lowSurrogate(tmp));
                    } else {
                        stringAddC(QChar(tmp));
                    }
                } else {
                    reportParseError(QLatin1String(XMLERR_ERRORPARSINGREFERENCE));
                    return false;
                }
                parseReference_charDataRead = true;
                next();
                break;
            case DoneN:
                if (!processReference())
                    return false;
                next();
                break;
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 4861, as _ZN23QXmlSimpleReaderPrivate15parseExternalIDEv
inline bool QXmlSimpleReaderPrivate::parseExternalID()
{
    const signed char Init             =  0;
    const signed char Sys              =  1; // parse 'SYSTEM'
    const signed char SysWS            =  2; // parse the whitespace after 'SYSTEM'
    const signed char SysSQ            =  3; // parse SystemLiteral with '
    const signed char SysSQ2           =  4; // parse SystemLiteral with '
    const signed char SysDQ            =  5; // parse SystemLiteral with "
    const signed char SysDQ2           =  6; // parse SystemLiteral with "
    const signed char Pub              =  7; // parse 'PUBLIC'
    const signed char PubWS            =  8; // parse the whitespace after 'PUBLIC'
    const signed char PubSQ            =  9; // parse PubidLiteral with '
    const signed char PubSQ2           = 10; // parse PubidLiteral with '
    const signed char PubDQ            = 11; // parse PubidLiteral with "
    const signed char PubDQ2           = 12; // parse PubidLiteral with "
    const signed char PubE             = 13; // finished parsing the PubidLiteral
    const signed char PubWS2           = 14; // parse the whitespace after the PubidLiteral
    const signed char PDone            = 15; // done if allowPublicID is true
    const signed char Done             = 16;

    const signed char InpSQ            = 0; // '
    const signed char InpDQ            = 1; // "
    const signed char InpS             = 2; // S
    const signed char InpP             = 3; // P
    const signed char InpWs            = 4; // white space
    const signed char InpUnknown       = 5;

    static const signed char table[15][6] = {
     /*  InpSQ    InpDQ    InpS     InpP     InpWs     InpUnknown */
        { -1,      -1,      Sys,     Pub,     -1,       -1      }, // Init
        { -1,      -1,      -1,      -1,      SysWS,    -1      }, // Sys
        { SysSQ,   SysDQ,   -1,      -1,      -1,       -1      }, // SysWS
        { Done,    SysSQ2,  SysSQ2,  SysSQ2,  SysSQ2,   SysSQ2  }, // SysSQ
        { Done,    SysSQ2,  SysSQ2,  SysSQ2,  SysSQ2,   SysSQ2  }, // SysSQ2
        { SysDQ2,  Done,    SysDQ2,  SysDQ2,  SysDQ2,   SysDQ2  }, // SysDQ
        { SysDQ2,  Done,    SysDQ2,  SysDQ2,  SysDQ2,   SysDQ2  }, // SysDQ2
        { -1,      -1,      -1,      -1,      PubWS,    -1      }, // Pub
        { PubSQ,   PubDQ,   -1,      -1,      -1,       -1      }, // PubWS
        { PubE,    -1,      PubSQ2,  PubSQ2,  PubSQ2,   PubSQ2  }, // PubSQ
        { PubE,    -1,      PubSQ2,  PubSQ2,  PubSQ2,   PubSQ2  }, // PubSQ2
        { -1,      PubE,    PubDQ2,  PubDQ2,  PubDQ2,   PubDQ2  }, // PubDQ
        { -1,      PubE,    PubDQ2,  PubDQ2,  PubDQ2,   PubDQ2  }, // PubDQ2
        { PDone,   PDone,   PDone,   PDone,   PubWS2,   PDone   }, // PubE
        { SysSQ,   SysDQ,   PDone,   PDone,   PDone,    PDone   }  // PubWS2
    };
    static_assert(Init == ItemInitState);
    signed char input;

    if (parseStack == nullptr || parseStack->isEmpty()) {
        systemId.clear();
        publicId.clear();
    }

    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parseExternalID);
    if (state < Init)
        return false;

    for (;;) {
        switch (state) {
            case PDone:
                if (parseExternalID_allowPublicID) {
                    publicId = string();
                    return true;
                } else {
                    reportParseError(QLatin1String(XMLERR_UNEXPECTEDCHARACTER));
                    return false;
                }
            case Done:
                return true;
            case -1:
                // Error
                reportParseError(QLatin1String(XMLERR_UNEXPECTEDCHARACTER));
                return false;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseExternalID, state);
            return false;
        }
        if (is_S(c)) {
            input = InpWs;
        } else if (c == QLatin1Char('\'')) {
            input = InpSQ;
        } else if (c == QLatin1Char('"')) {
            input = InpDQ;
        } else if (c == QLatin1Char('S')) {
            input = InpS;
        } else if (c == QLatin1Char('P')) {
            input = InpP;
        } else {
            input = InpUnknown;
        }
        state = table[state][input];

        switch (state) {
            case Sys:
                parseString_s = QLatin1String("SYSTEM");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseExternalID, state);
                    return false;
                }
                break;
            case SysWS:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseExternalID, state);
                    return false;
                }
                break;
            case SysSQ:
            case SysDQ:
                stringClear();
                next();
                break;
            case SysSQ2:
            case SysDQ2:
                stringAddC();
                next();
                break;
            case Pub:
                parseString_s = QLatin1String("PUBLIC");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseExternalID, state);
                    return false;
                }
                break;
            case PubWS:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseExternalID, state);
                    return false;
                }
                break;
            case PubSQ:
            case PubDQ:
                stringClear();
                next();
                break;
            case PubSQ2:
            case PubDQ2:
                stringAddC();
                next();
                break;
            case PubE:
                next();
                break;
            case PubWS2:
                publicId = string();
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseExternalID, state);
                    return false;
                }
                break;
            case Done:
                systemId = string();
                next();
                break;
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 5176, as _ZN23QXmlSimpleReaderPrivate16parsePEReferenceEv
inline bool QXmlSimpleReaderPrivate::parsePEReference()
{
    const signed char Init             = 0;
    const signed char Next             = 1;
    const signed char Name             = 2;
    const signed char NameR            = 3; // same as Name, but already reported
    const signed char Done             = 4;

    const signed char InpSemi          = 0; // ;
    const signed char InpPer           = 1; // %
    const signed char InpUnknown       = 2;

    static const signed char table[4][3] = {
     /*  InpSemi  InpPer  InpUnknown */
        { -1,      Next,   -1    }, // Init
        { -1,      -1,     Name  }, // Next
        { Done,    -1,     -1    }, // Name
        { Done,    -1,     -1    }  // NameR
    };
    static_assert(Init == ItemInitState);
    signed char input;

    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parsePEReference);
    if (state < Init)
        return false;

    for (;;) {
        switch (state) {
            case Name:
                {
                    bool skipIt = true;
                    QString xmlRefString;

                    QMap<QString,QString>::Iterator it;
                    it = parameterEntities.find(ref());
                    if (it != parameterEntities.end()) {
                        skipIt = false;
                        xmlRefString = *it;
                    } else if (entityRes) {
                        QMap<QString,QXmlSimpleReaderPrivate::ExternParameterEntity>::Iterator it2;
                        it2 = externParameterEntities.find(ref());
                        QXmlInputSource *ret = nullptr;
                        if (it2 != externParameterEntities.end()) {
                            if (!entityRes->resolveEntity((*it2).publicId, (*it2).systemId, ret)) {
                                delete ret;
                                reportParseError(entityRes->errorString());
                                return false;
                            }
                            if (ret) {
                                QString buffer = ret->data();
                                while (!buffer.isEmpty()) {
                                    xmlRefString += buffer;
                                    ret->fetchData();
                                    buffer = ret->data();
                                }
                                delete ret;
                                if (!stripTextDecl(xmlRefString)) {
                                    reportParseError(QLatin1String(XMLERR_ERRORINTEXTDECL));
                                    return false;
                                }
                                skipIt = false;
                            }
                        }
                    }

                    if (skipIt) {
                        if (contentHnd) {
                            if (!contentHnd->skippedEntity(QLatin1Char('%') + ref())) {
                                reportParseError(contentHnd->errorString());
                                return false;
                            }
                        }
                    } else {
                        if (parsePEReference_context == InEntityValue) {
                            // Included in literal
                            if (!insertXmlRef(xmlRefString, ref(), true))
                                return false;
                        } else if (parsePEReference_context == InDTD) {
                            // Included as PE
                            if (!insertXmlRef(QLatin1Char(' ') + xmlRefString + QLatin1Char(' '), ref(), false))
                                return false;
                        }
                    }
                }
                state = NameR;
                break;
            case Done:
                return true;
            case -1:
                // Error
                reportParseError(QLatin1String(XMLERR_LETTEREXPECTED));
                return false;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parsePEReference, state);
            return false;
        }
        if (c == QLatin1Char(';')) {
            input = InpSemi;
        } else if (c == QLatin1Char('%')) {
            input = InpPer;
        } else {
            input = InpUnknown;
        }
        state = table[state][input];

        switch (state) {
            case Next:
                next();
                break;
            case Name:
            case NameR:
                parseName_useRef = true;
                if (!parseName()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parsePEReference, state);
                    return false;
                }
                break;
            case Done:
                next();
                break;
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 5024, as _ZN23QXmlSimpleReaderPrivate15parseMarkupdeclEv
inline bool QXmlSimpleReaderPrivate::parseMarkupdecl()
{
    const signed char Init             = 0;
    const signed char Lt               = 1; // < was read
    const signed char Em               = 2; // ! was read
    const signed char CE               = 3; // E was read
    const signed char Qm               = 4; // ? was read
    const signed char Dash             = 5; // - was read
    const signed char CA               = 6; // A was read
    const signed char CEL              = 7; // EL was read
    const signed char CEN              = 8; // EN was read
    const signed char CN               = 9; // N was read
    const signed char Done             = 10;

    const signed char InpLt            = 0; // <
    const signed char InpQm            = 1; // ?
    const signed char InpEm            = 2; // !
    const signed char InpDash          = 3; // -
    const signed char InpA             = 4; // A
    const signed char InpE             = 5; // E
    const signed char InpL             = 6; // L
    const signed char InpN             = 7; // N
    const signed char InpUnknown       = 8;

    static const signed char table[4][9] = {
     /*  InpLt  InpQm  InpEm  InpDash  InpA   InpE   InpL   InpN   InpUnknown */
        { Lt,    -1,    -1,    -1,      -1,    -1,    -1,    -1,    -1     }, // Init
        { -1,    Qm,    Em,    -1,      -1,    -1,    -1,    -1,    -1     }, // Lt
        { -1,    -1,    -1,    Dash,    CA,    CE,    -1,    CN,    -1     }, // Em
        { -1,    -1,    -1,    -1,      -1,    -1,    CEL,   CEN,   -1     }  // CE
    };
    static_assert(Init == ItemInitState);
    signed char input;

    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parseMarkupdecl);
    if (state < Init)
        return false;

    for (;;) {
        switch (state) {
            case Qm:
                if (contentHnd) {
                    if (!contentHnd->processingInstruction(name(),string())) {
                        reportParseError(contentHnd->errorString());
                        return false;
                    }
                }
                return true;
            case Dash:
                if (lexicalHnd) {
                    if (!lexicalHnd->comment(string())) {
                        reportParseError(lexicalHnd->errorString());
                        return false;
                    }
                }
                return true;
            case CA:
                return true;
            case CEL:
                return true;
            case CEN:
                return true;
            case CN:
                return true;
            case Done:
                return true;
            case -1:
                // Error
                reportParseError(QLatin1String(XMLERR_LETTEREXPECTED));
                return false;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseMarkupdecl, state);
            return false;
        }
        if (c == QLatin1Char('<')) {
            input = InpLt;
        } else if (c == QLatin1Char('?')) {
            input = InpQm;
        } else if (c == QLatin1Char('!')) {
            input = InpEm;
        } else if (c == QLatin1Char('-')) {
            input = InpDash;
        } else if (c == QLatin1Char('A')) {
            input = InpA;
        } else if (c == QLatin1Char('E')) {
            input = InpE;
        } else if (c == QLatin1Char('L')) {
            input = InpL;
        } else if (c == QLatin1Char('N')) {
            input = InpN;
        } else {
            input = InpUnknown;
        }
        state = table[state][input];

        switch (state) {
            case Lt:
                next();
                break;
            case Em:
                next();
                break;
            case CE:
                next();
                break;
            case Qm:
                parsePI_xmldecl = false;
                if (!parsePI()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseMarkupdecl, state);
                    return false;
                }
                break;
            case Dash:
                if (!parseComment()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseMarkupdecl, state);
                    return false;
                }
                break;
            case CA:
                if (!parseAttlistDecl()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseMarkupdecl, state);
                    return false;
                }
                break;
            case CEL:
                if (!parseElementDecl()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseMarkupdecl, state);
                    return false;
                }
                break;
            case CEN:
                if (!parseEntityDecl()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseMarkupdecl, state);
                    return false;
                }
                break;
            case CN:
                if (!parseNotationDecl()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseMarkupdecl, state);
                    return false;
                }
                break;
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 5309, as _ZN23QXmlSimpleReaderPrivate16parseAttlistDeclEv
inline bool QXmlSimpleReaderPrivate::parseAttlistDecl()
{
    const signed char Init             =  0;
    const signed char Attlist          =  1; // parse the string "ATTLIST"
    const signed char Ws               =  2; // whitespace read
    const signed char Name             =  3; // parse name
    const signed char Ws1              =  4; // whitespace read
    const signed char Attdef           =  5; // parse the AttDef
    const signed char Ws2              =  6; // whitespace read
    const signed char Atttype          =  7; // parse the AttType
    const signed char Ws3              =  8; // whitespace read
    const signed char DDecH            =  9; // DefaultDecl with #
    const signed char DefReq           = 10; // parse the string "REQUIRED"
    const signed char DefImp           = 11; // parse the string "IMPLIED"
    const signed char DefFix           = 12; // parse the string "FIXED"
    const signed char Attval           = 13; // parse the AttValue
    const signed char Ws4              = 14; // whitespace read
    const signed char Done             = 15;

    const signed char InpWs            = 0; // white space
    const signed char InpGt            = 1; // >
    const signed char InpHash          = 2; // #
    const signed char InpA             = 3; // A
    const signed char InpI             = 4; // I
    const signed char InpF             = 5; // F
    const signed char InpR             = 6; // R
    const signed char InpUnknown       = 7;

    static const signed char table[15][8] = {
     /*  InpWs    InpGt    InpHash  InpA      InpI     InpF     InpR     InpUnknown */
        { -1,      -1,      -1,      Attlist,  -1,      -1,      -1,      -1      }, // Init
        { Ws,      -1,      -1,      -1,       -1,      -1,      -1,      -1      }, // Attlist
        { -1,      -1,      -1,      Name,     Name,    Name,    Name,    Name    }, // Ws
        { Ws1,     Done,    Attdef,  Attdef,   Attdef,  Attdef,  Attdef,  Attdef  }, // Name
        { -1,      Done,    Attdef,  Attdef,   Attdef,  Attdef,  Attdef,  Attdef  }, // Ws1
        { Ws2,     -1,      -1,      -1,       -1,      -1,      -1,      -1      }, // Attdef
        { -1,      Atttype, Atttype, Atttype,  Atttype, Atttype, Atttype, Atttype }, // Ws2
        { Ws3,     -1,      -1,      -1,       -1,      -1,      -1,      -1      }, // Attype
        { -1,      Attval,  DDecH,   Attval,   Attval,  Attval,  Attval,  Attval  }, // Ws3
        { -1,      -1,      -1,      -1,       DefImp,  DefFix,  DefReq,  -1      }, // DDecH
        { Ws4,     Ws4,     -1,      -1,       -1,      -1,      -1,      -1      }, // DefReq
        { Ws4,     Ws4,     -1,      -1,       -1,      -1,      -1,      -1      }, // DefImp
        { Ws3,     -1,      -1,      -1,       -1,      -1,      -1,      -1      }, // DefFix
        { Ws4,     Ws4,     -1,      -1,       -1,      -1,      -1,      -1      }, // Attval
        { -1,      Done,    Attdef,  Attdef,   Attdef,  Attdef,  Attdef,  Attdef  }  // Ws4
    };
    static_assert(Init == ItemInitState);
    signed char input;

    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parseAttlistDecl);
    if (state < Init)
        return false;

    for (;;) {
        switch (state) {
            case Name:
                attDeclEName = name();
                break;
            case Attdef:
                attDeclAName = name();
                break;
            case Done:
                return true;
            case -1:
                // Error
                reportParseError(QLatin1String(XMLERR_LETTEREXPECTED));
                return false;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseAttlistDecl, state);
            return false;
        }
        if (is_S(c)) {
            input = InpWs;
        } else if (c == QLatin1Char('>')) {
            input = InpGt;
        } else if (c == QLatin1Char('#')) {
            input = InpHash;
        } else if (c == QLatin1Char('A')) {
            input = InpA;
        } else if (c == QLatin1Char('I')) {
            input = InpI;
        } else if (c == QLatin1Char('F')) {
            input = InpF;
        } else if (c == QLatin1Char('R')) {
            input = InpR;
        } else {
            input = InpUnknown;
        }
        state = table[state][input];

        switch (state) {
            case Attlist:
                parseString_s = QLatin1String("ATTLIST");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttlistDecl, state);
                    return false;
                }
                break;
            case Ws:
            case Ws1:
            case Ws2:
            case Ws3:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttlistDecl, state);
                    return false;
                }
                break;
            case Name:
                parseName_useRef = false;
                if (!parseName()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttlistDecl, state);
                    return false;
                }
                break;
            case Attdef:
                parseName_useRef = false;
                if (!parseName()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttlistDecl, state);
                    return false;
                }
                break;
            case Atttype:
                if (!parseAttType()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttlistDecl, state);
                    return false;
                }
                break;
            case DDecH:
                next();
                break;
            case DefReq:
                parseString_s = QLatin1String("REQUIRED");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttlistDecl, state);
                    return false;
                }
                break;
            case DefImp:
                parseString_s = QLatin1String("IMPLIED");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttlistDecl, state);
                    return false;
                }
                break;
            case DefFix:
                parseString_s = QLatin1String("FIXED");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttlistDecl, state);
                    return false;
                }
                break;
            case Attval:
                if (!parseAttValue()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttlistDecl, state);
                    return false;
                }
                break;
            case Ws4:
                if (declHnd) {
                    // ### not all values are computed yet...
                    if (!declHnd->attributeDecl(attDeclEName, attDeclAName, QLatin1String(""), QLatin1String(""), QLatin1String(""))) {
                        reportParseError(declHnd->errorString());
                        return false;
                    }
                }
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttlistDecl, state);
                    return false;
                }
                break;
            case Done:
                next();
                break;
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 5492, as _ZN23QXmlSimpleReaderPrivate12parseAttTypeEv
inline bool QXmlSimpleReaderPrivate::parseAttType()
{
    const signed char Init             =  0;
    const signed char ST               =  1; // StringType
    const signed char TTI              =  2; // TokenizedType starting with 'I'
    const signed char TTI2             =  3; // TokenizedType helpstate
    const signed char TTI3             =  4; // TokenizedType helpstate
    const signed char TTE              =  5; // TokenizedType starting with 'E'
    const signed char TTEY             =  6; // TokenizedType starting with 'ENTITY'
    const signed char TTEI             =  7; // TokenizedType starting with 'ENTITI'
    const signed char N                =  8; // N read (TokenizedType or Notation)
    const signed char TTNM             =  9; // TokenizedType starting with 'NM'
    const signed char TTNM2            = 10; // TokenizedType helpstate
    const signed char NO               = 11; // Notation
    const signed char NO2              = 12; // Notation helpstate
    const signed char NO3              = 13; // Notation helpstate
    const signed char NOName           = 14; // Notation, read name
    const signed char NO4              = 15; // Notation helpstate
    const signed char EN               = 16; // Enumeration
    const signed char ENNmt            = 17; // Enumeration, read Nmtoken
    const signed char EN2              = 18; // Enumeration helpstate
    const signed char ADone            = 19; // almost done (make next and accept)
    const signed char Done             = 20;

    const signed char InpWs            =  0; // whitespace
    const signed char InpOp            =  1; // (
    const signed char InpCp            =  2; //)
    const signed char InpPipe          =  3; // |
    const signed char InpC             =  4; // C
    const signed char InpE             =  5; // E
    const signed char InpI             =  6; // I
    const signed char InpM             =  7; // M
    const signed char InpN             =  8; // N
    const signed char InpO             =  9; // O
    const signed char InpR             = 10; // R
    const signed char InpS             = 11; // S
    const signed char InpY             = 12; // Y
    const signed char InpUnknown       = 13;

    static const signed char table[19][14] = {
     /*  InpWs    InpOp    InpCp    InpPipe  InpC     InpE     InpI     InpM     InpN     InpO     InpR     InpS     InpY     InpUnknown */
        { -1,      EN,      -1,      -1,      ST,      TTE,     TTI,     -1,      N,       -1,      -1,      -1,      -1,      -1     }, // Init
        { Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done   }, // ST
        { Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    TTI2,    Done,    Done,    Done   }, // TTI
        { Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    TTI3,    Done,    Done   }, // TTI2
        { Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done   }, // TTI3
        { -1,      -1,      -1,      -1,      -1,      -1,      TTEI,    -1,      -1,      -1,      -1,      -1,      TTEY,    -1     }, // TTE
        { Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done   }, // TTEY
        { Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done   }, // TTEI
        { -1,      -1,      -1,      -1,      -1,      -1,      -1,      TTNM,    -1,      NO,      -1,      -1,      -1,      -1     }, // N
        { Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    TTNM2,   Done,    Done   }, // TTNM
        { Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done,    Done   }, // TTNM2
        { NO2,     -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1     }, // NO
        { -1,      NO3,     -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1     }, // NO2
        { NOName,  NOName,  NOName,  NOName,  NOName,  NOName,  NOName,  NOName,  NOName,  NOName,  NOName,  NOName,  NOName,  NOName }, // NO3
        { NO4,     -1,      ADone,   NO3,     -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1     }, // NOName
        { -1,      -1,      ADone,   NO3,     -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1     }, // NO4
        { -1,      -1,      ENNmt,   -1,      ENNmt,   ENNmt,   ENNmt,   ENNmt,   ENNmt,   ENNmt,   ENNmt,   ENNmt,   ENNmt,   ENNmt  }, // EN
        { EN2,     -1,      ADone,   EN,      -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1     }, // ENNmt
        { -1,      -1,      ADone,   EN,      -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1,      -1     }  // EN2
    };
    static_assert(Init == ItemInitState);
    signed char input;

    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parseAttType);
    if (state < Init)
        return false;

    for (;;) {
        switch (state) {
            case ADone:
                return true;
            case Done:
                return true;
            case -1:
                // Error
                reportParseError(QLatin1String(XMLERR_LETTEREXPECTED));
                return false;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseAttType, state);
            return false;
        }
        if (is_S(c)) {
            input = InpWs;
        } else if (c == QLatin1Char('(')) {
            input = InpOp;
        } else if (c == QLatin1Char(')')) {
            input = InpCp;
        } else if (c == QLatin1Char('|')) {
            input = InpPipe;
        } else if (c == QLatin1Char('C')) {
            input = InpC;
        } else if (c == QLatin1Char('E')) {
            input = InpE;
        } else if (c == QLatin1Char('I')) {
            input = InpI;
        } else if (c == QLatin1Char('M')) {
            input = InpM;
        } else if (c == QLatin1Char('N')) {
            input = InpN;
        } else if (c == QLatin1Char('O')) {
            input = InpO;
        } else if (c == QLatin1Char('R')) {
            input = InpR;
        } else if (c == QLatin1Char('S')) {
            input = InpS;
        } else if (c == QLatin1Char('Y')) {
            input = InpY;
        } else {
            input = InpUnknown;
        }
        state = table[state][input];

        switch (state) {
            case ST:
                parseString_s = QLatin1String("CDATA");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttType, state);
                    return false;
                }
                break;
            case TTI:
                parseString_s = QLatin1String("ID");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttType, state);
                    return false;
                }
                break;
            case TTI2:
                parseString_s = QLatin1String("REF");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttType, state);
                    return false;
                }
                break;
            case TTI3:
                next(); // S
                break;
            case TTE:
                parseString_s = QLatin1String("ENTIT");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttType, state);
                    return false;
                }
                break;
            case TTEY:
                next(); // Y
                break;
            case TTEI:
                parseString_s = QLatin1String("IES");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttType, state);
                    return false;
                }
                break;
            case N:
                next(); // N
                break;
            case TTNM:
                parseString_s = QLatin1String("MTOKEN");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttType, state);
                    return false;
                }
                break;
            case TTNM2:
                next(); // S
                break;
            case NO:
                parseString_s = QLatin1String("OTATION");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttType, state);
                    return false;
                }
                break;
            case NO2:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttType, state);
                    return false;
                }
                break;
            case NO3:
                if (!next_eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttType, state);
                    return false;
                }
                break;
            case NOName:
                parseName_useRef = false;
                if (!parseName()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttType, state);
                    return false;
                }
                break;
            case NO4:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttType, state);
                    return false;
                }
                break;
            case EN:
                if (!next_eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttType, state);
                    return false;
                }
                break;
            case ENNmt:
                if (!parseNmtoken()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttType, state);
                    return false;
                }
                break;
            case EN2:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttType, state);
                    return false;
                }
                break;
            case ADone:
                next();
                break;
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 5729, as _ZN23QXmlSimpleReaderPrivate13parseAttValueEv
inline bool QXmlSimpleReaderPrivate::parseAttValue()
{
    const signed char Init             = 0;
    const signed char Dq               = 1; // double quotes were read
    const signed char DqRef            = 2; // read references in double quotes
    const signed char DqC              = 3; // signed character read in double quotes
    const signed char Sq               = 4; // single quotes were read
    const signed char SqRef            = 5; // read references in single quotes
    const signed char SqC              = 6; // signed character read in single quotes
    const signed char Done             = 7;

    const signed char InpDq            = 0; // "
    const signed char InpSq            = 1; // '
    const signed char InpAmp           = 2; // &
    const signed char InpLt            = 3; // <
    const signed char InpUnknown       = 4;

    static const signed char table[7][5] = {
     /*  InpDq  InpSq  InpAmp  InpLt InpUnknown */
        { Dq,    Sq,    -1,     -1,   -1    }, // Init
        { Done,  DqC,   DqRef,  -1,   DqC   }, // Dq
        { Done,  DqC,   DqRef,  -1,   DqC   }, // DqRef
        { Done,  DqC,   DqRef,  -1,   DqC   }, // DqC
        { SqC,   Done,  SqRef,  -1,   SqC   }, // Sq
        { SqC,   Done,  SqRef,  -1,   SqC   }, // SqRef
        { SqC,   Done,  SqRef,  -1,   SqC   }  // SqRef
    };
    static_assert(Init == ItemInitState);
    signed char input;

    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parseAttValue);
    if (state < Init)
        return false;

    for (;;) {
        switch (state) {
            case Done:
                return true;
            case -1:
                // Error
                reportParseError(QLatin1String(XMLERR_UNEXPECTEDCHARACTER));
                return false;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseAttValue, state);
            return false;
        }
        if (c == QLatin1Char('"')) {
            input = InpDq;
        } else if (c == QLatin1Char('\'')) {
            input = InpSq;
        } else if (c == QLatin1Char('&')) {
            input = InpAmp;
        } else if (c == QLatin1Char('<')) {
            input = InpLt;
        } else {
            input = InpUnknown;
        }
        state = table[state][input];

        switch (state) {
            case Dq:
            case Sq:
                stringClear();
                next();
                break;
            case DqRef:
            case SqRef:
                parseReference_context = InAttributeValue;
                if (!parseReference()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseAttValue, state);
                    return false;
                }
                break;
            case DqC:
            case SqC:
                stringAddC();
                next();
                break;
            case Done:
                next();
                break;
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 5823, as _ZN23QXmlSimpleReaderPrivate16parseElementDeclEv
inline bool QXmlSimpleReaderPrivate::parseElementDecl()
{
    const signed char Init             =  0;
    const signed char Elem             =  1; // parse the beginning string
    const signed char Ws1              =  2; // whitespace required
    const signed char Nam              =  3; // parse Name
    const signed char Ws2              =  4; // whitespace required
    const signed char Empty            =  5; // read EMPTY
    const signed char Any              =  6; // read ANY
    const signed char Cont             =  7; // read contentspec (except ANY or EMPTY)
    const signed char Mix              =  8; // read Mixed
    const signed char Mix2             =  9; //
    const signed char Mix3             = 10; //
    const signed char MixN1            = 11; //
    const signed char MixN2            = 12; //
    const signed char MixN3            = 13; //
    const signed char MixN4            = 14; //
    const signed char Cp               = 15; // parse cp
    const signed char Cp2              = 16; //
    const signed char WsD              = 17; // eat whitespace before Done
    const signed char Done             = 18;

    const signed char InpWs            =  0;
    const signed char InpGt            =  1; // >
    const signed char InpPipe          =  2; // |
    const signed char InpOp            =  3; // (
    const signed char InpCp            =  4; //)
    const signed char InpHash          =  5; // #
    const signed char InpQm            =  6; // ?
    const signed char InpAst           =  7; // *
    const signed char InpPlus          =  8; // +
    const signed char InpA             =  9; // A
    const signed char InpE             = 10; // E
    const signed char InpL             = 11; // L
    const signed char InpUnknown       = 12;

    static const signed char table[18][13] = {
     /*  InpWs   InpGt  InpPipe  InpOp  InpCp   InpHash  InpQm  InpAst  InpPlus  InpA    InpE    InpL    InpUnknown */
        { -1,     -1,    -1,      -1,    -1,     -1,      -1,    -1,     -1,      -1,     -1,     Elem,   -1     }, // Init
        { Ws1,    -1,    -1,      -1,    -1,     -1,      -1,    -1,     -1,      -1,     -1,     -1,     -1     }, // Elem
        { -1,     -1,    -1,      -1,    -1,     -1,      -1,    -1,     -1,      Nam,    Nam,    Nam,    Nam    }, // Ws1
        { Ws2,    -1,    -1,      -1,    -1,     -1,      -1,    -1,     -1,      -1,     -1,     -1,     -1     }, // Nam
        { -1,     -1,    -1,      Cont,  -1,     -1,      -1,    -1,     -1,      Any,    Empty,  -1,     -1     }, // Ws2
        { WsD,    Done,  -1,      -1,    -1,     -1,      -1,    -1,     -1,      -1,     -1,     -1,     -1     }, // Empty
        { WsD,    Done,  -1,      -1,    -1,     -1,      -1,    -1,     -1,      -1,     -1,     -1,     -1     }, // Any
        { -1,     -1,    -1,      Cp,    Cp,     Mix,     -1,    -1,     -1,      Cp,     Cp,     Cp,     Cp     }, // Cont
        { Mix2,   -1,    MixN1,   -1,    Mix3,   -1,      -1,    -1,     -1,      -1,     -1,     -1,     -1     }, // Mix
        { -1,     -1,    MixN1,   -1,    Mix3,   -1,      -1,    -1,     -1,      -1,     -1,     -1,     -1     }, // Mix2
        { WsD,    Done,  -1,      -1,    -1,     -1,      -1,    WsD,    -1,      -1,     -1,     -1,     -1     }, // Mix3
        { -1,     -1,    -1,      -1,    -1,     -1,      -1,    -1,     -1,      MixN2,  MixN2,  MixN2,  MixN2  }, // MixN1
        { MixN3,  -1,    MixN1,   -1,    MixN4,  -1,      -1,    -1,     -1,      -1,     -1,     -1,     -1     }, // MixN2
        { -1,     -1,    MixN1,   -1,    MixN4,  -1,      -1,    -1,     -1,      -1,     -1,     -1,     -1     }, // MixN3
        { -1,     -1,    -1,      -1,    -1,     -1,      -1,    WsD,    -1,      -1,     -1,     -1,     -1     }, // MixN4
        { WsD,    Done,  -1,      -1,    -1,     -1,      Cp2,   Cp2,    Cp2,     -1,     -1,     -1,     -1     }, // Cp
        { WsD,    Done,  -1,      -1,    -1,     -1,      -1,    -1,     -1,      -1,     -1,     -1,     -1     }, // Cp2
        { -1,     Done,  -1,      -1,    -1,     -1,      -1,    -1,     -1,      -1,     -1,     -1,     -1     }  // WsD
    };
    static_assert(Init == ItemInitState);
    signed char input;

    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parseElementDecl);
    if (state < Init)
        return false;

    for (;;) {
        switch (state) {
            case Done:
                return true;
            case -1:
                reportParseError(QLatin1String(XMLERR_UNEXPECTEDCHARACTER));
                return false;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseElementDecl, state);
            return false;
        }
        if (is_S(c)) {
            input = InpWs;
        } else if (c == QLatin1Char('>')) {
            input = InpGt;
        } else if (c == QLatin1Char('|')) {
            input = InpPipe;
        } else if (c == QLatin1Char('(')) {
            input = InpOp;
        } else if (c == QLatin1Char(')')) {
            input = InpCp;
        } else if (c == QLatin1Char('#')) {
            input = InpHash;
        } else if (c == QLatin1Char('?')) {
            input = InpQm;
        } else if (c == QLatin1Char('*')) {
            input = InpAst;
        } else if (c == QLatin1Char('+')) {
            input = InpPlus;
        } else if (c == QLatin1Char('A')) {
            input = InpA;
        } else if (c == QLatin1Char('E')) {
            input = InpE;
        } else if (c == QLatin1Char('L')) {
            input = InpL;
        } else {
            input = InpUnknown;
        }
        state = table[state][input];

        switch (state) {
            case Elem:
                parseString_s = QLatin1String("LEMENT");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseElementDecl, state);
                    return false;
                }
                break;
            case Ws1:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseElementDecl, state);
                    return false;
                }
                break;
            case Nam:
                parseName_useRef = false;
                if (!parseName()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseElementDecl, state);
                    return false;
                }
                break;
            case Ws2:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseElementDecl, state);
                    return false;
                }
                break;
            case Empty:
                parseString_s = QLatin1String("EMPTY");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseElementDecl, state);
                    return false;
                }
                break;
            case Any:
                parseString_s = QLatin1String("ANY");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseElementDecl, state);
                    return false;
                }
                break;
            case Cont:
                if (!next_eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseElementDecl, state);
                    return false;
                }
                break;
            case Mix:
                parseString_s = QLatin1String("#PCDATA");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseElementDecl, state);
                    return false;
                }
                break;
            case Mix2:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseElementDecl, state);
                    return false;
                }
                break;
            case Mix3:
                next();
                break;
            case MixN1:
                if (!next_eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseElementDecl, state);
                    return false;
                }
                break;
            case MixN2:
                parseName_useRef = false;
                if (!parseName()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseElementDecl, state);
                    return false;
                }
                break;
            case MixN3:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseElementDecl, state);
                    return false;
                }
                break;
            case MixN4:
                next();
                break;
            case Cp:
                if (!parseChoiceSeq()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseElementDecl, state);
                    return false;
                }
                break;
            case Cp2:
                next();
                break;
            case WsD:
                if (!next_eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseElementDecl, state);
                    return false;
                }
                break;
            case Done:
                next();
                break;
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 6043, as _ZN23QXmlSimpleReaderPrivate17parseNotationDeclEv
inline bool QXmlSimpleReaderPrivate::parseNotationDecl()
{
    const signed char Init             = 0;
    const signed char Not              = 1; // read NOTATION
    const signed char Ws1              = 2; // eat whitespaces
    const signed char Nam              = 3; // read Name
    const signed char Ws2              = 4; // eat whitespaces
    const signed char ExtID            = 5; // parse ExternalID
    const signed char ExtIDR           = 6; // same as ExtID, but already reported
    const signed char Ws3              = 7; // eat whitespaces
    const signed char Done             = 8;

    const signed char InpWs            = 0;
    const signed char InpGt            = 1; // >
    const signed char InpN             = 2; // N
    const signed char InpUnknown       = 3;

    static const signed char table[8][4] = {
     /*  InpWs   InpGt  InpN    InpUnknown */
        { -1,     -1,    Not,    -1     }, // Init
        { Ws1,    -1,    -1,     -1     }, // Not
        { -1,     -1,    Nam,    Nam    }, // Ws1
        { Ws2,    Done,  -1,     -1     }, // Nam
        { -1,     Done,  ExtID,  ExtID  }, // Ws2
        { Ws3,    Done,  -1,     -1     }, // ExtID
        { Ws3,    Done,  -1,     -1     }, // ExtIDR
        { -1,     Done,  -1,     -1     }  // Ws3
    };
    static_assert(Init == ItemInitState);
    signed char input;

    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parseNotationDecl);
    if (state < Init)
        return false;

    for (;;) {
        switch (state) {
            case ExtID:
                // call the handler
                if (dtdHnd) {
                    if (!dtdHnd->notationDecl(name(), publicId, systemId)) {
                        reportParseError(dtdHnd->errorString());
                        return false;
                    }
                }
                state = ExtIDR;
                break;
            case Done:
                return true;
            case -1:
                // Error
                reportParseError(QLatin1String(XMLERR_UNEXPECTEDCHARACTER));
                return false;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseNotationDecl, state);
            return false;
        }
        if (is_S(c)) {
            input = InpWs;
        } else if (c == QLatin1Char('>')) {
            input = InpGt;
        } else if (c == QLatin1Char('N')) {
            input = InpN;
        } else {
            input = InpUnknown;
        }
        state = table[state][input];

        switch (state) {
            case Not:
                parseString_s = QLatin1String("NOTATION");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseNotationDecl, state);
                    return false;
                }
                break;
            case Ws1:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseNotationDecl, state);
                    return false;
                }
                break;
            case Nam:
                parseName_useRef = false;
                if (!parseName()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseNotationDecl, state);
                    return false;
                }
                break;
            case Ws2:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseNotationDecl, state);
                    return false;
                }
                break;
            case ExtID:
            case ExtIDR:
                parseExternalID_allowPublicID = true;
                if (!parseExternalID()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseNotationDecl, state);
                    return false;
                }
                break;
            case Ws3:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseNotationDecl, state);
                    return false;
                }
                break;
            case Done:
                next();
                break;
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 6168, as _ZN23QXmlSimpleReaderPrivate14parseChoiceSeqEv
inline bool QXmlSimpleReaderPrivate::parseChoiceSeq()
{
    return parseNestedFrames(FrameType::ChoiceSeq);
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 6354, as _ZN23QXmlSimpleReaderPrivate15parseEntityDeclEv
inline bool QXmlSimpleReaderPrivate::parseEntityDecl()
{
    const signed char Init             =  0;
    const signed char Ent              =  1; // parse "ENTITY"
    const signed char Ws1              =  2; // white space read
    const signed char Name             =  3; // parse name
    const signed char Ws2              =  4; // white space read
    const signed char EValue           =  5; // parse entity value
    const signed char EValueR          =  6; // same as EValue, but already reported
    const signed char ExtID            =  7; // parse ExternalID
    const signed char Ws3              =  8; // white space read
    const signed char Ndata            =  9; // parse "NDATA"
    const signed char Ws4              = 10; // white space read
    const signed char NNam             = 11; // parse name
    const signed char NNamR            = 12; // same as NNam, but already reported
    const signed char PEDec            = 13; // parse PEDecl
    const signed char Ws6              = 14; // white space read
    const signed char PENam            = 15; // parse name
    const signed char Ws7              = 16; // white space read
    const signed char PEVal            = 17; // parse entity value
    const signed char PEValR           = 18; // same as PEVal, but already reported
    const signed char PEEID            = 19; // parse ExternalID
    const signed char PEEIDR           = 20; // same as PEEID, but already reported
    const signed char WsE              = 21; // white space read
    const signed char Done             = 22;
    const signed char EDDone           = 23; // done, but also report an external, unparsed entity decl

    const signed char InpWs            = 0; // white space
    const signed char InpPer           = 1; // %
    const signed char InpQuot          = 2; // " or '
    const signed char InpGt            = 3; // >
    const signed char InpN             = 4; // N
    const signed char InpUnknown       = 5;

    static const signed char table[22][6] = {
     /*  InpWs  InpPer  InpQuot  InpGt  InpN    InpUnknown */
        { -1,    -1,     -1,      -1,    Ent,    -1      }, // Init
        { Ws1,   -1,     -1,      -1,    -1,     -1      }, // Ent
        { -1,    PEDec,  -1,      -1,    Name,   Name    }, // Ws1
        { Ws2,   -1,     -1,      -1,    -1,     -1      }, // Name
        { -1,    -1,     EValue,  -1,    -1,     ExtID   }, // Ws2
        { WsE,   -1,     -1,      Done,  -1,     -1      }, // EValue
        { WsE,   -1,     -1,      Done,  -1,     -1      }, // EValueR
        { Ws3,   -1,     -1,      EDDone,-1,     -1      }, // ExtID
        { -1,    -1,     -1,      EDDone,Ndata,  -1      }, // Ws3
        { Ws4,   -1,     -1,      -1,    -1,     -1      }, // Ndata
        { -1,    -1,     -1,      -1,    NNam,   NNam    }, // Ws4
        { WsE,   -1,     -1,      Done,  -1,     -1      }, // NNam
        { WsE,   -1,     -1,      Done,  -1,     -1      }, // NNamR
        { Ws6,   -1,     -1,      -1,    -1,     -1      }, // PEDec
        { -1,    -1,     -1,      -1,    PENam,  PENam   }, // Ws6
        { Ws7,   -1,     -1,      -1,    -1,     -1      }, // PENam
        { -1,    -1,     PEVal,   -1,    -1,     PEEID   }, // Ws7
        { WsE,   -1,     -1,      Done,  -1,     -1      }, // PEVal
        { WsE,   -1,     -1,      Done,  -1,     -1      }, // PEValR
        { WsE,   -1,     -1,      Done,  -1,     -1      }, // PEEID
        { WsE,   -1,     -1,      Done,  -1,     -1      }, // PEEIDR
        { -1,    -1,     -1,      Done,  -1,     -1      }  // WsE
    };
    static_assert(Init == ItemInitState);
    signed char input;

    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parseEntityDecl);
    if (state < Init)
        return false;

    for (;;) {
        switch (state) {
            case EValue:
                if ( !entityExist(name())) {
                    QString errorMessage;
                    if (isExpandedEntityValueTooLarge(&errorMessage)) {
                        reportParseError(errorMessage);
                        return false;
                    }

                    entities.insert(name(), string());
                    if (declHnd) {
                        if (!declHnd->internalEntityDecl(name(), string())) {
                            reportParseError(declHnd->errorString());
                            return false;
                        }
                    }
                }
                state = EValueR;
                break;
            case NNam:
                if ( !entityExist(name())) {
                    externEntities.insert(name(), QXmlSimpleReaderPrivate::ExternEntity(publicId, systemId, ref()));
                    if (dtdHnd) {
                        if (!dtdHnd->unparsedEntityDecl(name(), publicId, systemId, ref())) {
                            reportParseError(declHnd->errorString());
                            return false;
                        }
                    }
                }
                state = NNamR;
                break;
            case PEVal:
                if ( !entityExist(name())) {
                    parameterEntities.insert(name(), string());
                    if (declHnd) {
                        if (!declHnd->internalEntityDecl(QLatin1Char('%') + name(), string())) {
                            reportParseError(declHnd->errorString());
                            return false;
                        }
                    }
                }
                state = PEValR;
                break;
            case PEEID:
                if ( !entityExist(name())) {
                    externParameterEntities.insert(name(), QXmlSimpleReaderPrivate::ExternParameterEntity(publicId, systemId));
                    if (declHnd) {
                        if (!declHnd->externalEntityDecl(QLatin1Char('%') + name(), publicId, systemId)) {
                            reportParseError(declHnd->errorString());
                            return false;
                        }
                    }
                }
                state = PEEIDR;
                break;
            case EDDone:
                if ( !entityExist(name())) {
                    externEntities.insert(name(), QXmlSimpleReaderPrivate::ExternEntity(publicId, systemId, QString()));
                    if (declHnd) {
                        if (!declHnd->externalEntityDecl(name(), publicId, systemId)) {
                            reportParseError(declHnd->errorString());
                            return false;
                        }
                    }
                }
                return true;
            case Done:
                return true;
            case -1:
                // Error
                reportParseError(QLatin1String(XMLERR_LETTEREXPECTED));
                return false;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseEntityDecl, state);
            return false;
        }
        if (is_S(c)) {
            input = InpWs;
        } else if (c == QLatin1Char('%')) {
            input = InpPer;
        } else if (c == QLatin1Char('"') || c == QLatin1Char('\'')) {
            input = InpQuot;
        } else if (c == QLatin1Char('>')) {
            input = InpGt;
        } else if (c == QLatin1Char('N')) {
            input = InpN;
        } else {
            input = InpUnknown;
        }
        state = table[state][input];

        switch (state) {
            case Ent:
                parseString_s = QLatin1String("NTITY");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseEntityDecl, state);
                    return false;
                }
                break;
            case Ws1:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseEntityDecl, state);
                    return false;
                }
                break;
            case Name:
                parseName_useRef = false;
                if (!parseName()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseEntityDecl, state);
                    return false;
                }
                break;
            case Ws2:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseEntityDecl, state);
                    return false;
                }
                break;
            case EValue:
            case EValueR:
                if (!parseEntityValue()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseEntityDecl, state);
                    return false;
                }
                break;
            case ExtID:
                parseExternalID_allowPublicID = false;
                if (!parseExternalID()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseEntityDecl, state);
                    return false;
                }
                break;
            case Ws3:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseEntityDecl, state);
                    return false;
                }
                break;
            case Ndata:
                parseString_s = QLatin1String("NDATA");
                if (!parseString()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseEntityDecl, state);
                    return false;
                }
                break;
            case Ws4:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseEntityDecl, state);
                    return false;
                }
                break;
            case NNam:
            case NNamR:
                parseName_useRef = true;
                if (!parseName()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseEntityDecl, state);
                    return false;
                }
                break;
            case PEDec:
                next();
                break;
            case Ws6:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseEntityDecl, state);
                    return false;
                }
                break;
            case PENam:
                parseName_useRef = false;
                if (!parseName()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseEntityDecl, state);
                    return false;
                }
                break;
            case Ws7:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseEntityDecl, state);
                    return false;
                }
                break;
            case PEVal:
            case PEValR:
                if (!parseEntityValue()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseEntityDecl, state);
                    return false;
                }
                break;
            case PEEID:
            case PEEIDR:
                parseExternalID_allowPublicID = false;
                if (!parseExternalID()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseEntityDecl, state);
                    return false;
                }
                break;
            case WsE:
                if (!eat_ws()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseEntityDecl, state);
                    return false;
                }
                break;
            case EDDone:
                next();
                break;
            case Done:
                next();
                break;
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 6639, as _ZN23QXmlSimpleReaderPrivate16parseEntityValueEv
inline bool QXmlSimpleReaderPrivate::parseEntityValue()
{
    const signed char Init             = 0;
    const signed char Dq               = 1; // EntityValue is double quoted
    const signed char DqC              = 2; // signed character
    const signed char DqPER            = 3; // PERefence
    const signed char DqRef            = 4; // Reference
    const signed char Sq               = 5; // EntityValue is double quoted
    const signed char SqC              = 6; // signed character
    const signed char SqPER            = 7; // PERefence
    const signed char SqRef            = 8; // Reference
    const signed char Done             = 9;

    const signed char InpDq            = 0; // "
    const signed char InpSq            = 1; // '
    const signed char InpAmp           = 2; // &
    const signed char InpPer           = 3; // %
    const signed char InpUnknown       = 4;

    static const signed char table[9][5] = {
     /*  InpDq  InpSq  InpAmp  InpPer  InpUnknown */
        { Dq,    Sq,    -1,     -1,     -1    }, // Init
        { Done,  DqC,   DqRef,  DqPER,  DqC   }, // Dq
        { Done,  DqC,   DqRef,  DqPER,  DqC   }, // DqC
        { Done,  DqC,   DqRef,  DqPER,  DqC   }, // DqPER
        { Done,  DqC,   DqRef,  DqPER,  DqC   }, // DqRef
        { SqC,   Done,  SqRef,  SqPER,  SqC   }, // Sq
        { SqC,   Done,  SqRef,  SqPER,  SqC   }, // SqC
        { SqC,   Done,  SqRef,  SqPER,  SqC   }, // SqPER
        { SqC,   Done,  SqRef,  SqPER,  SqC   }  // SqRef
    };
    static_assert(Init == ItemInitState);
    signed char input;

    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parseEntityValue);
    if (state < Init)
        return false;

    for (;;) {
        switch (state) {
            case Done:
                return true;
            case -1:
                // Error
                reportParseError(QLatin1String(XMLERR_LETTEREXPECTED));
                return false;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseEntityValue, state);
            return false;
        }
        if (c == QLatin1Char('"')) {
            input = InpDq;
        } else if (c == QLatin1Char('\'')) {
            input = InpSq;
        } else if (c == QLatin1Char('&')) {
            input = InpAmp;
        } else if (c == QLatin1Char('%')) {
            input = InpPer;
        } else {
            input = InpUnknown;
        }
        state = table[state][input];

        switch (state) {
            case Dq:
            case Sq:
                stringClear();
                next();
                break;
            case DqC:
            case SqC:
                stringAddC();
                next();
                break;
            case DqPER:
            case SqPER:
                parsePEReference_context = InEntityValue;
                if (!parsePEReference()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseEntityValue, state);
                    return false;
                }
                break;
            case DqRef:
            case SqRef:
                parseReference_context = InEntityValue;
                if (!parseReference()) {
                    parseFailed(&QXmlSimpleReaderPrivate::parseEntityValue, state);
                    return false;
                }
                break;
            case Done:
                next();
                break;
        }
    }
    return false;
}

//  from ../qt5compat/src/core5/sax/qxml.cpp, line 7432, as _ZN23QXmlSimpleReaderPrivate11parseStringEv
inline bool QXmlSimpleReaderPrivate::parseString()
{
    const signed char InpCharExpected  = 0; // the character that was expected
    const signed char InpUnknown       = 1;

    signed char input;

    if (parseStack == nullptr || parseStack->isEmpty())
        Done = parseString_s.size();

    // state in this function is the position in the parseString_s string.
    // Note: it's fine to use int here, because parseString_s is only used
    // for pre-defined constant strings, and each of them has <= 20 characters.
    int state = tryUnwindParseStack(&QXmlSimpleReaderPrivate::parseString);
    if (state < 0)
        return false;

    for (;;) {
        if (state == Done) {
            return true;
        }

        if (atEnd()) {
            unexpectedEof(&QXmlSimpleReaderPrivate::parseString, state);
            return false;
        }
        if (c == parseString_s[(int)state]) {
            input = InpCharExpected;
        } else {
            input = InpUnknown;
        }
        if (input == InpCharExpected) {
            state++;
        } else {
            // Error
            reportParseError(QLatin1String(XMLERR_UNEXPECTEDCHARACTER));
            return false;
        }

        next();
    }
    return false;
}
//  -----------------------------------------------------------------------

//  QXmlSimpleReaderPrivate::~QXmlSimpleReaderPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivateD1Ev(QXmlSimpleReaderPrivate *self) {
  delete self;
}

//  QXmlSimpleReaderPrivate::QXmlSimpleReaderPrivate(QXmlSimpleReader
//      *reader)
extern "C" Q_DECL_EXPORT
QXmlSimpleReaderPrivate *ritual_ZN23QXmlSimpleReaderPrivateC1EP16QXmlSimpleReader(
    QXmlSimpleReader *reader) {
  return new QXmlSimpleReaderPrivate(reader);
}

//  void QXmlSimpleReaderPrivate::initIncrementalParsing()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivate22initIncrementalParsingEv(
    QXmlSimpleReaderPrivate *self) {
  self->initIncrementalParsing();
}

//  const QString &QXmlSimpleReaderPrivate::string()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QXmlSimpleReaderPrivate6stringEv(
    QXmlSimpleReaderPrivate *self) {
  return new QString(self->string());
}

//  void QXmlSimpleReaderPrivate::stringClear()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivate11stringClearEv(
    QXmlSimpleReaderPrivate *self) {
  self->stringClear();
}

//  void QXmlSimpleReaderPrivate::stringAddC()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivate10stringAddCEv(
    QXmlSimpleReaderPrivate *self) {
  self->stringAddC();
}

//  void QXmlSimpleReaderPrivate::nameClear()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivate9nameClearEv(
    QXmlSimpleReaderPrivate *self) {
  self->nameClear();
}

//  void QXmlSimpleReaderPrivate::nameAddC()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivate8nameAddCEv(
    QXmlSimpleReaderPrivate *self) {
  self->nameAddC();
}

//  void QXmlSimpleReaderPrivate::refClear()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivate8refClearEv(
    QXmlSimpleReaderPrivate *self) {
  self->refClear();
}

//  void QXmlSimpleReaderPrivate::refAddC()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivate7refAddCEv(
    QXmlSimpleReaderPrivate *self) {
  self->refAddC();
}

//  void QXmlSimpleReaderPrivate::next()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivate4nextEv(
    QXmlSimpleReaderPrivate *self) {
  self->next();
}

//  bool QXmlSimpleReaderPrivate::atEnd()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate5atEndEv(
    QXmlSimpleReaderPrivate *self) {
  return self->atEnd();
}

//  void QXmlSimpleReaderPrivate::init(const QXmlInputSource *i)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivate4initEPK15QXmlInputSource(
    QXmlSimpleReaderPrivate *self,
    const QXmlInputSource *i) {
  self->init(i);
}

//  void QXmlSimpleReaderPrivate::initData()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivate8initDataEv(
    QXmlSimpleReaderPrivate *self) {
  self->initData();
}

//  bool QXmlSimpleReaderPrivate::entityExist(const QString &a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QXmlSimpleReaderPrivate11entityExistERK7QString(
    const QXmlSimpleReaderPrivate *self,
    const QString *a0) {
  return self->entityExist(*a0);
}

//  bool QXmlSimpleReaderPrivate::processElementEmptyTag()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate22processElementEmptyTagEv(
    QXmlSimpleReaderPrivate *self) {
  return self->processElementEmptyTag();
}

//  bool QXmlSimpleReaderPrivate::processElementAttribute()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate23processElementAttributeEv(
    QXmlSimpleReaderPrivate *self) {
  return self->processElementAttribute();
}

//  bool QXmlSimpleReaderPrivate::processReference()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate16processReferenceEv(
    QXmlSimpleReaderPrivate *self) {
  return self->processReference();
}

//  bool QXmlSimpleReaderPrivate::insertXmlRef(const QString &a0, const
//      QString &a1, bool a2)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate12insertXmlRefERK7QStringS2_b(
    QXmlSimpleReaderPrivate *self,
    const QString *a0,
    const QString *a1,
    bool a2) {
  return self->insertXmlRef(*a0, *a1, a2);
}

//  bool QXmlSimpleReaderPrivate::reportEndEntities()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate17reportEndEntitiesEv(
    QXmlSimpleReaderPrivate *self) {
  return self->reportEndEntities();
}

//  void QXmlSimpleReaderPrivate::reportParseError(const QString &error)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivate16reportParseErrorERK7QString(
    QXmlSimpleReaderPrivate *self,
    const QString *error) {
  self->reportParseError(*error);
}

//  bool QXmlSimpleReaderPrivate::isExpandedEntityValueTooLarge(QString
//      *errorMessage)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate29isExpandedEntityValueTooLargeEP7QString(
    QXmlSimpleReaderPrivate *self,
    QString *errorMessage) {
  return self->isExpandedEntityValueTooLarge(errorMessage);
}

//  QXmlSimpleReader *QXmlSimpleReaderPrivate::q_func()
extern "C" Q_DECL_EXPORT
QXmlSimpleReader *ritual_ZN23QXmlSimpleReaderPrivate6q_funcEv(
    QXmlSimpleReaderPrivate *self) {
  return self->q_func();
}

//  const QXmlSimpleReader *QXmlSimpleReaderPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QXmlSimpleReader *ritual_ZNK23QXmlSimpleReaderPrivate6q_funcEv(
    const QXmlSimpleReaderPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qchar.h>

//  reads the data member QString QXmlSimpleReaderPrivate::doctype
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate7doctype(
    QXmlSimpleReaderPrivate *self) {
  return new QString(self->doctype);
}

//  writes the data member QString QXmlSimpleReaderPrivate::doctype
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate7doctype(
    QXmlSimpleReaderPrivate *self,
    const QString *value) {
  self->doctype = *value;
}

//  reads the data member QString QXmlSimpleReaderPrivate::xmlVersion
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate10xmlVersion(
    QXmlSimpleReaderPrivate *self) {
  return new QString(self->xmlVersion);
}

//  writes the data member QString QXmlSimpleReaderPrivate::xmlVersion
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate10xmlVersion(
    QXmlSimpleReaderPrivate *self,
    const QString *value) {
  self->xmlVersion = *value;
}

//  reads the data member QString QXmlSimpleReaderPrivate::encoding
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate8encoding(
    QXmlSimpleReaderPrivate *self) {
  return new QString(self->encoding);
}

//  writes the data member QString QXmlSimpleReaderPrivate::encoding
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate8encoding(
    QXmlSimpleReaderPrivate *self,
    const QString *value) {
  self->encoding = *value;
}

//  reads the data member Standalone QXmlSimpleReaderPrivate::standalone
extern "C" Q_DECL_EXPORT
QXmlSimpleReaderPrivate::Standalone ritual_get_23QXmlSimpleReaderPrivate10standalone(
    QXmlSimpleReaderPrivate *self) {
  return self->standalone;
}

//  writes the data member Standalone QXmlSimpleReaderPrivate::standalone
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate10standalone(
    QXmlSimpleReaderPrivate *self,
    QXmlSimpleReaderPrivate::Standalone value) {
  self->standalone = value;
}

//  reads the data member QString QXmlSimpleReaderPrivate::publicId
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate8publicId(
    QXmlSimpleReaderPrivate *self) {
  return new QString(self->publicId);
}

//  writes the data member QString QXmlSimpleReaderPrivate::publicId
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate8publicId(
    QXmlSimpleReaderPrivate *self,
    const QString *value) {
  self->publicId = *value;
}

//  reads the data member QString QXmlSimpleReaderPrivate::systemId
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate8systemId(
    QXmlSimpleReaderPrivate *self) {
  return new QString(self->systemId);
}

//  writes the data member QString QXmlSimpleReaderPrivate::systemId
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate8systemId(
    QXmlSimpleReaderPrivate *self,
    const QString *value) {
  self->systemId = *value;
}

//  reads the data member QString QXmlSimpleReaderPrivate::thisPublicId
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate12thisPublicId(
    QXmlSimpleReaderPrivate *self) {
  return new QString(self->thisPublicId);
}

//  writes the data member QString QXmlSimpleReaderPrivate::thisPublicId
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate12thisPublicId(
    QXmlSimpleReaderPrivate *self,
    const QString *value) {
  self->thisPublicId = *value;
}

//  reads the data member QString QXmlSimpleReaderPrivate::thisSystemId
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate12thisSystemId(
    QXmlSimpleReaderPrivate *self) {
  return new QString(self->thisSystemId);
}

//  writes the data member QString QXmlSimpleReaderPrivate::thisSystemId
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate12thisSystemId(
    QXmlSimpleReaderPrivate *self,
    const QString *value) {
  self->thisSystemId = *value;
}

//  reads the data member QString QXmlSimpleReaderPrivate::attDeclEName
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate12attDeclEName(
    QXmlSimpleReaderPrivate *self) {
  return new QString(self->attDeclEName);
}

//  writes the data member QString QXmlSimpleReaderPrivate::attDeclEName
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate12attDeclEName(
    QXmlSimpleReaderPrivate *self,
    const QString *value) {
  self->attDeclEName = *value;
}

//  reads the data member QString QXmlSimpleReaderPrivate::attDeclAName
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate12attDeclAName(
    QXmlSimpleReaderPrivate *self) {
  return new QString(self->attDeclAName);
}

//  writes the data member QString QXmlSimpleReaderPrivate::attDeclAName
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate12attDeclAName(
    QXmlSimpleReaderPrivate *self,
    const QString *value) {
  self->attDeclAName = *value;
}

//  reads the data member bool QXmlSimpleReaderPrivate::useNamespaces
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlSimpleReaderPrivate13useNamespaces(
    QXmlSimpleReaderPrivate *self) {
  return self->useNamespaces;
}

//  writes the data member bool QXmlSimpleReaderPrivate::useNamespaces
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate13useNamespaces(
    QXmlSimpleReaderPrivate *self,
    bool value) {
  self->useNamespaces = value;
}

//  reads the data member bool QXmlSimpleReaderPrivate::useNamespacePrefixes
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlSimpleReaderPrivate20useNamespacePrefixes(
    QXmlSimpleReaderPrivate *self) {
  return self->useNamespacePrefixes;
}

//  writes the data member bool QXmlSimpleReaderPrivate::useNamespacePrefixes
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate20useNamespacePrefixes(
    QXmlSimpleReaderPrivate *self,
    bool value) {
  self->useNamespacePrefixes = value;
}

//  reads the data member bool
//      QXmlSimpleReaderPrivate::reportWhitespaceCharData
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlSimpleReaderPrivate24reportWhitespaceCharData(
    QXmlSimpleReaderPrivate *self) {
  return self->reportWhitespaceCharData;
}

//  writes the data member bool
//      QXmlSimpleReaderPrivate::reportWhitespaceCharData
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate24reportWhitespaceCharData(
    QXmlSimpleReaderPrivate *self,
    bool value) {
  self->reportWhitespaceCharData = value;
}

//  reads the data member bool QXmlSimpleReaderPrivate::reportEntities
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlSimpleReaderPrivate14reportEntities(
    QXmlSimpleReaderPrivate *self) {
  return self->reportEntities;
}

//  writes the data member bool QXmlSimpleReaderPrivate::reportEntities
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate14reportEntities(
    QXmlSimpleReaderPrivate *self,
    bool value) {
  self->reportEntities = value;
}

//  reads the data member QXmlAttributes QXmlSimpleReaderPrivate::attList
extern "C" Q_DECL_EXPORT
QXmlAttributes *ritual_get_23QXmlSimpleReaderPrivate7attList(
    QXmlSimpleReaderPrivate *self) {
  return &self->attList;
}

//  writes the data member QXmlAttributes QXmlSimpleReaderPrivate::attList
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate7attList(
    QXmlSimpleReaderPrivate *self,
    const QXmlAttributes *value) {
  self->attList = *value;
}

//  reads the data member bool QXmlSimpleReaderPrivate::contentCharDataRead
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlSimpleReaderPrivate19contentCharDataRead(
    QXmlSimpleReaderPrivate *self) {
  return self->contentCharDataRead;
}

//  writes the data member bool QXmlSimpleReaderPrivate::contentCharDataRead
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate19contentCharDataRead(
    QXmlSimpleReaderPrivate *self,
    bool value) {
  self->contentCharDataRead = value;
}

//  reads the data member bool
//      QXmlSimpleReaderPrivate::skipped_entity_in_content
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlSimpleReaderPrivate25skipped_entity_in_content(
    QXmlSimpleReaderPrivate *self) {
  return self->skipped_entity_in_content;
}

//  writes the data member bool
//      QXmlSimpleReaderPrivate::skipped_entity_in_content
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate25skipped_entity_in_content(
    QXmlSimpleReaderPrivate *self,
    bool value) {
  self->skipped_entity_in_content = value;
}

//  reads the data member QString QXmlSimpleReaderPrivate::error
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate5error(
    QXmlSimpleReaderPrivate *self) {
  return new QString(self->error);
}

//  writes the data member QString QXmlSimpleReaderPrivate::error
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate5error(
    QXmlSimpleReaderPrivate *self,
    const QString *value) {
  self->error = *value;
}

//  reads the data member bool QXmlSimpleReaderPrivate::parsePI_xmldecl
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlSimpleReaderPrivate15parsePI_xmldecl(
    QXmlSimpleReaderPrivate *self) {
  return self->parsePI_xmldecl;
}

//  writes the data member bool QXmlSimpleReaderPrivate::parsePI_xmldecl
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate15parsePI_xmldecl(
    QXmlSimpleReaderPrivate *self,
    bool value) {
  self->parsePI_xmldecl = value;
}

//  reads the data member bool QXmlSimpleReaderPrivate::parseName_useRef
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlSimpleReaderPrivate16parseName_useRef(
    QXmlSimpleReaderPrivate *self) {
  return self->parseName_useRef;
}

//  writes the data member bool QXmlSimpleReaderPrivate::parseName_useRef
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate16parseName_useRef(
    QXmlSimpleReaderPrivate *self,
    bool value) {
  self->parseName_useRef = value;
}

//  reads the data member bool
//      QXmlSimpleReaderPrivate::parseReference_charDataRead
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlSimpleReaderPrivate27parseReference_charDataRead(
    QXmlSimpleReaderPrivate *self) {
  return self->parseReference_charDataRead;
}

//  writes the data member bool
//      QXmlSimpleReaderPrivate::parseReference_charDataRead
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate27parseReference_charDataRead(
    QXmlSimpleReaderPrivate *self,
    bool value) {
  self->parseReference_charDataRead = value;
}

//  reads the data member EntityRecognitionContext
//      QXmlSimpleReaderPrivate::parseReference_context
extern "C" Q_DECL_EXPORT
QXmlSimpleReaderPrivate::EntityRecognitionContext ritual_get_23QXmlSimpleReaderPrivate22parseReference_context(
    QXmlSimpleReaderPrivate *self) {
  return self->parseReference_context;
}

//  writes the data member EntityRecognitionContext
//      QXmlSimpleReaderPrivate::parseReference_context
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate22parseReference_context(
    QXmlSimpleReaderPrivate *self,
    QXmlSimpleReaderPrivate::EntityRecognitionContext value) {
  self->parseReference_context = value;
}

//  reads the data member bool
//      QXmlSimpleReaderPrivate::parseExternalID_allowPublicID
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlSimpleReaderPrivate29parseExternalID_allowPublicID(
    QXmlSimpleReaderPrivate *self) {
  return self->parseExternalID_allowPublicID;
}

//  writes the data member bool
//      QXmlSimpleReaderPrivate::parseExternalID_allowPublicID
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate29parseExternalID_allowPublicID(
    QXmlSimpleReaderPrivate *self,
    bool value) {
  self->parseExternalID_allowPublicID = value;
}

//  reads the data member EntityRecognitionContext
//      QXmlSimpleReaderPrivate::parsePEReference_context
extern "C" Q_DECL_EXPORT
QXmlSimpleReaderPrivate::EntityRecognitionContext ritual_get_23QXmlSimpleReaderPrivate24parsePEReference_context(
    QXmlSimpleReaderPrivate *self) {
  return self->parsePEReference_context;
}

//  writes the data member EntityRecognitionContext
//      QXmlSimpleReaderPrivate::parsePEReference_context
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate24parsePEReference_context(
    QXmlSimpleReaderPrivate *self,
    QXmlSimpleReaderPrivate::EntityRecognitionContext value) {
  self->parsePEReference_context = value;
}

//  reads the data member QString QXmlSimpleReaderPrivate::parseString_s
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate13parseString_s(
    QXmlSimpleReaderPrivate *self) {
  return new QString(self->parseString_s);
}

//  writes the data member QString QXmlSimpleReaderPrivate::parseString_s
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate13parseString_s(
    QXmlSimpleReaderPrivate *self,
    const QString *value) {
  self->parseString_s = *value;
}

//  reads the data member QStack<ParseState> *
//      QXmlSimpleReaderPrivate::parseStack
extern "C" Q_DECL_EXPORT
QStack<QXmlSimpleReaderPrivate::ParseState> *ritual_get_23QXmlSimpleReaderPrivate10parseStack(
    QXmlSimpleReaderPrivate *self) {
  return self->parseStack;
}

//  writes the data member QStack<ParseState> *
//      QXmlSimpleReaderPrivate::parseStack
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate10parseStack(
    QXmlSimpleReaderPrivate *self,
    QStack<QXmlSimpleReaderPrivate::ParseState> *value) {
  self->parseStack = value;
}

//  reads the data member bool QXmlSimpleReaderPrivate::xmldecl_possible
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlSimpleReaderPrivate16xmldecl_possible(
    QXmlSimpleReaderPrivate *self) {
  return self->xmldecl_possible;
}

//  writes the data member bool QXmlSimpleReaderPrivate::xmldecl_possible
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate16xmldecl_possible(
    QXmlSimpleReaderPrivate *self,
    bool value) {
  self->xmldecl_possible = value;
}

//  reads the data member bool QXmlSimpleReaderPrivate::doctype_read
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlSimpleReaderPrivate12doctype_read(
    QXmlSimpleReaderPrivate *self) {
  return self->doctype_read;
}

//  writes the data member bool QXmlSimpleReaderPrivate::doctype_read
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate12doctype_read(
    QXmlSimpleReaderPrivate *self,
    bool value) {
  self->doctype_read = value;
}

//  reads the data member bool QXmlSimpleReaderPrivate::startDTDwasReported
extern "C" Q_DECL_EXPORT
bool ritual_get_23QXmlSimpleReaderPrivate19startDTDwasReported(
    QXmlSimpleReaderPrivate *self) {
  return self->startDTDwasReported;
}

//  writes the data member bool QXmlSimpleReaderPrivate::startDTDwasReported
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate19startDTDwasReported(
    QXmlSimpleReaderPrivate *self,
    bool value) {
  self->startDTDwasReported = value;
}

//  reads the data member signed char QXmlSimpleReaderPrivate::Done
extern "C" Q_DECL_EXPORT
signed char ritual_get_23QXmlSimpleReaderPrivate4Done(
    QXmlSimpleReaderPrivate *self) {
  return self->Done;
}

//  writes the data member signed char QXmlSimpleReaderPrivate::Done
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate4Done(
    QXmlSimpleReaderPrivate *self,
    signed char value) {
  self->Done = value;
}

//  reads the data member QXmlContentHandler *
//      QXmlSimpleReaderPrivate::contentHnd
extern "C" Q_DECL_EXPORT
QXmlContentHandler *ritual_get_23QXmlSimpleReaderPrivate10contentHnd(
    QXmlSimpleReaderPrivate *self) {
  return self->contentHnd;
}

//  writes the data member QXmlContentHandler *
//      QXmlSimpleReaderPrivate::contentHnd
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate10contentHnd(
    QXmlSimpleReaderPrivate *self,
    QXmlContentHandler *value) {
  self->contentHnd = value;
}

//  reads the data member QXmlErrorHandler *
//      QXmlSimpleReaderPrivate::errorHnd
extern "C" Q_DECL_EXPORT
QXmlErrorHandler *ritual_get_23QXmlSimpleReaderPrivate8errorHnd(
    QXmlSimpleReaderPrivate *self) {
  return self->errorHnd;
}

//  writes the data member QXmlErrorHandler *
//      QXmlSimpleReaderPrivate::errorHnd
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate8errorHnd(
    QXmlSimpleReaderPrivate *self,
    QXmlErrorHandler *value) {
  self->errorHnd = value;
}

//  reads the data member QXmlDTDHandler * QXmlSimpleReaderPrivate::dtdHnd
extern "C" Q_DECL_EXPORT
QXmlDTDHandler *ritual_get_23QXmlSimpleReaderPrivate6dtdHnd(
    QXmlSimpleReaderPrivate *self) {
  return self->dtdHnd;
}

//  writes the data member QXmlDTDHandler * QXmlSimpleReaderPrivate::dtdHnd
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate6dtdHnd(
    QXmlSimpleReaderPrivate *self,
    QXmlDTDHandler *value) {
  self->dtdHnd = value;
}

//  reads the data member QXmlEntityResolver *
//      QXmlSimpleReaderPrivate::entityRes
extern "C" Q_DECL_EXPORT
QXmlEntityResolver *ritual_get_23QXmlSimpleReaderPrivate9entityRes(
    QXmlSimpleReaderPrivate *self) {
  return self->entityRes;
}

//  writes the data member QXmlEntityResolver *
//      QXmlSimpleReaderPrivate::entityRes
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate9entityRes(
    QXmlSimpleReaderPrivate *self,
    QXmlEntityResolver *value) {
  self->entityRes = value;
}

//  reads the data member QXmlLexicalHandler *
//      QXmlSimpleReaderPrivate::lexicalHnd
extern "C" Q_DECL_EXPORT
QXmlLexicalHandler *ritual_get_23QXmlSimpleReaderPrivate10lexicalHnd(
    QXmlSimpleReaderPrivate *self) {
  return self->lexicalHnd;
}

//  writes the data member QXmlLexicalHandler *
//      QXmlSimpleReaderPrivate::lexicalHnd
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate10lexicalHnd(
    QXmlSimpleReaderPrivate *self,
    QXmlLexicalHandler *value) {
  self->lexicalHnd = value;
}

//  reads the data member QXmlDeclHandler * QXmlSimpleReaderPrivate::declHnd
extern "C" Q_DECL_EXPORT
QXmlDeclHandler *ritual_get_23QXmlSimpleReaderPrivate7declHnd(
    QXmlSimpleReaderPrivate *self) {
  return self->declHnd;
}

//  writes the data member QXmlDeclHandler * QXmlSimpleReaderPrivate::declHnd
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate7declHnd(
    QXmlSimpleReaderPrivate *self,
    QXmlDeclHandler *value) {
  self->declHnd = value;
}

//  reads the data member QXmlInputSource *
//      QXmlSimpleReaderPrivate::inputSource
extern "C" Q_DECL_EXPORT
QXmlInputSource *ritual_get_23QXmlSimpleReaderPrivate11inputSource(
    QXmlSimpleReaderPrivate *self) {
  return self->inputSource;
}

//  writes the data member QXmlInputSource *
//      QXmlSimpleReaderPrivate::inputSource
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate11inputSource(
    QXmlSimpleReaderPrivate *self,
    QXmlInputSource *value) {
  self->inputSource = value;
}

//  reads the data member QChar QXmlSimpleReaderPrivate::c
extern "C" Q_DECL_EXPORT
QChar *ritual_get_23QXmlSimpleReaderPrivate1c(
    QXmlSimpleReaderPrivate *self) {
  return &self->c;
}

//  writes the data member QChar QXmlSimpleReaderPrivate::c
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate1c(
    QXmlSimpleReaderPrivate *self,
    const QChar *value) {
  self->c = *value;
}

//  reads the data member int QXmlSimpleReaderPrivate::lineNr
extern "C" Q_DECL_EXPORT
int ritual_get_23QXmlSimpleReaderPrivate6lineNr(
    QXmlSimpleReaderPrivate *self) {
  return self->lineNr;
}

//  writes the data member int QXmlSimpleReaderPrivate::lineNr
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate6lineNr(
    QXmlSimpleReaderPrivate *self,
    int value) {
  self->lineNr = value;
}

//  reads the data member int QXmlSimpleReaderPrivate::columnNr
extern "C" Q_DECL_EXPORT
int ritual_get_23QXmlSimpleReaderPrivate8columnNr(
    QXmlSimpleReaderPrivate *self) {
  return self->columnNr;
}

//  writes the data member int QXmlSimpleReaderPrivate::columnNr
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate8columnNr(
    QXmlSimpleReaderPrivate *self,
    int value) {
  self->columnNr = value;
}

//  reads the data member QString QXmlSimpleReaderPrivate::nameValue
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate9nameValue(
    QXmlSimpleReaderPrivate *self) {
  return new QString(self->nameValue);
}

//  writes the data member QString QXmlSimpleReaderPrivate::nameValue
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate9nameValue(
    QXmlSimpleReaderPrivate *self,
    const QString *value) {
  self->nameValue = *value;
}

//  reads the data member int QXmlSimpleReaderPrivate::nameArrayPos
extern "C" Q_DECL_EXPORT
int ritual_get_23QXmlSimpleReaderPrivate12nameArrayPos(
    QXmlSimpleReaderPrivate *self) {
  return self->nameArrayPos;
}

//  writes the data member int QXmlSimpleReaderPrivate::nameArrayPos
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate12nameArrayPos(
    QXmlSimpleReaderPrivate *self,
    int value) {
  self->nameArrayPos = value;
}

//  reads the data member int QXmlSimpleReaderPrivate::nameValueLen
extern "C" Q_DECL_EXPORT
int ritual_get_23QXmlSimpleReaderPrivate12nameValueLen(
    QXmlSimpleReaderPrivate *self) {
  return self->nameValueLen;
}

//  writes the data member int QXmlSimpleReaderPrivate::nameValueLen
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate12nameValueLen(
    QXmlSimpleReaderPrivate *self,
    int value) {
  self->nameValueLen = value;
}

//  reads the data member QString QXmlSimpleReaderPrivate::refValue
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate8refValue(
    QXmlSimpleReaderPrivate *self) {
  return new QString(self->refValue);
}

//  writes the data member QString QXmlSimpleReaderPrivate::refValue
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate8refValue(
    QXmlSimpleReaderPrivate *self,
    const QString *value) {
  self->refValue = *value;
}

//  reads the data member int QXmlSimpleReaderPrivate::refArrayPos
extern "C" Q_DECL_EXPORT
int ritual_get_23QXmlSimpleReaderPrivate11refArrayPos(
    QXmlSimpleReaderPrivate *self) {
  return self->refArrayPos;
}

//  writes the data member int QXmlSimpleReaderPrivate::refArrayPos
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate11refArrayPos(
    QXmlSimpleReaderPrivate *self,
    int value) {
  self->refArrayPos = value;
}

//  reads the data member int QXmlSimpleReaderPrivate::refValueLen
extern "C" Q_DECL_EXPORT
int ritual_get_23QXmlSimpleReaderPrivate11refValueLen(
    QXmlSimpleReaderPrivate *self) {
  return self->refValueLen;
}

//  writes the data member int QXmlSimpleReaderPrivate::refValueLen
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate11refValueLen(
    QXmlSimpleReaderPrivate *self,
    int value) {
  self->refValueLen = value;
}

//  reads the data member QString QXmlSimpleReaderPrivate::stringValue
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate11stringValue(
    QXmlSimpleReaderPrivate *self) {
  return new QString(self->stringValue);
}

//  writes the data member QString QXmlSimpleReaderPrivate::stringValue
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate11stringValue(
    QXmlSimpleReaderPrivate *self,
    const QString *value) {
  self->stringValue = *value;
}

//  reads the data member int QXmlSimpleReaderPrivate::stringArrayPos
extern "C" Q_DECL_EXPORT
int ritual_get_23QXmlSimpleReaderPrivate14stringArrayPos(
    QXmlSimpleReaderPrivate *self) {
  return self->stringArrayPos;
}

//  writes the data member int QXmlSimpleReaderPrivate::stringArrayPos
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate14stringArrayPos(
    QXmlSimpleReaderPrivate *self,
    int value) {
  self->stringArrayPos = value;
}

//  reads the data member int QXmlSimpleReaderPrivate::stringValueLen
extern "C" Q_DECL_EXPORT
int ritual_get_23QXmlSimpleReaderPrivate14stringValueLen(
    QXmlSimpleReaderPrivate *self) {
  return self->stringValueLen;
}

//  writes the data member int QXmlSimpleReaderPrivate::stringValueLen
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate14stringValueLen(
    QXmlSimpleReaderPrivate *self,
    int value) {
  self->stringValueLen = value;
}

//  reads the data member QString QXmlSimpleReaderPrivate::emptyStr
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QXmlSimpleReaderPrivate8emptyStr(
    QXmlSimpleReaderPrivate *self) {
  return new QString(self->emptyStr);
}

//  writes the data member QString QXmlSimpleReaderPrivate::emptyStr
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate8emptyStr(
    QXmlSimpleReaderPrivate *self,
    const QString *value) {
  self->emptyStr = *value;
}

//  reads the data member QXmlSimpleReader * QXmlSimpleReaderPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QXmlSimpleReader *ritual_get_23QXmlSimpleReaderPrivate5q_ptr(
    QXmlSimpleReaderPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QXmlSimpleReader * QXmlSimpleReaderPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate5q_ptr(
    QXmlSimpleReaderPrivate *self,
    QXmlSimpleReader *value) {
  self->q_ptr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <iterator>

//  bool QXmlSimpleReaderPrivate::resumeSuspendedCall()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate19resumeSuspendedCallEv(
    QXmlSimpleReaderPrivate *self) {
  return self->resumeSuspendedCall();
}

//  void QXmlSimpleReaderPrivate::stringAddC(QChar a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivate10stringAddCE5QChar(
    QXmlSimpleReaderPrivate *self,
    const QChar *a0) {
  self->stringAddC(*a0);
}

//  const QString &QXmlSimpleReaderPrivate::name()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QXmlSimpleReaderPrivate4nameEv(
    QXmlSimpleReaderPrivate *self) {
  return new QString(self->name());
}

//  void QXmlSimpleReaderPrivate::nameAddC(QChar a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivate8nameAddCE5QChar(
    QXmlSimpleReaderPrivate *self,
    const QChar *a0) {
  self->nameAddC(*a0);
}

//  const QString &QXmlSimpleReaderPrivate::ref()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QXmlSimpleReaderPrivate3refEv(
    QXmlSimpleReaderPrivate *self) {
  return new QString(self->ref());
}

//  void QXmlSimpleReaderPrivate::refAddC(QChar a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QXmlSimpleReaderPrivate7refAddCE5QChar(
    QXmlSimpleReaderPrivate *self,
    const QChar *a0) {
  self->refAddC(*a0);
}

//  bool QXmlSimpleReaderPrivate::eat_ws()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate6eat_wsEv(
    QXmlSimpleReaderPrivate *self) {
  return self->eat_ws();
}

//  bool QXmlSimpleReaderPrivate::next_eat_ws()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate11next_eat_wsEv(
    QXmlSimpleReaderPrivate *self) {
  return self->next_eat_ws();
}

//  bool QXmlSimpleReaderPrivate::parseBeginOrContinue(int state, bool
//      incremental)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate20parseBeginOrContinueEib(
    QXmlSimpleReaderPrivate *self,
    int state,
    bool incremental) {
  return self->parseBeginOrContinue(state, incremental);
}

//  bool QXmlSimpleReaderPrivate::parseNestedFrames(FrameType outermost)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate17parseNestedFramesENS_9FrameTypeE(
    QXmlSimpleReaderPrivate *self,
    QXmlSimpleReaderPrivate::FrameType outermost) {
  return self->parseNestedFrames(outermost);
}

//  FrameParseResult QXmlSimpleReaderPrivate::parseElementFrame(int &state)
extern "C" Q_DECL_EXPORT
QXmlSimpleReaderPrivate::FrameParseResult ritual_ZN23QXmlSimpleReaderPrivate17parseElementFrameERi(
    QXmlSimpleReaderPrivate *self,
    int *state) {
  return self->parseElementFrame(*state);
}

//  FrameParseResult QXmlSimpleReaderPrivate::parseContentFrame(int &state)
extern "C" Q_DECL_EXPORT
QXmlSimpleReaderPrivate::FrameParseResult ritual_ZN23QXmlSimpleReaderPrivate17parseContentFrameERi(
    QXmlSimpleReaderPrivate *self,
    int *state) {
  return self->parseContentFrame(*state);
}

//  FrameParseResult QXmlSimpleReaderPrivate::parseChoiceSeqFrame(int &state)
extern "C" Q_DECL_EXPORT
QXmlSimpleReaderPrivate::FrameParseResult ritual_ZN23QXmlSimpleReaderPrivate19parseChoiceSeqFrameERi(
    QXmlSimpleReaderPrivate *self,
    int *state) {
  return self->parseChoiceSeqFrame(*state);
}

//  bool QXmlSimpleReaderPrivate::parseProlog()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate11parsePrologEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseProlog();
}

//  bool QXmlSimpleReaderPrivate::parseElement()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate12parseElementEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseElement();
}

//  bool QXmlSimpleReaderPrivate::processElementETagBegin2()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate24processElementETagBegin2Ev(
    QXmlSimpleReaderPrivate *self) {
  return self->processElementETagBegin2();
}

//  bool QXmlSimpleReaderPrivate::parseMisc()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate9parseMiscEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseMisc();
}

//  bool QXmlSimpleReaderPrivate::parseContent()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate12parseContentEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseContent();
}

//  bool QXmlSimpleReaderPrivate::parsePI()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate7parsePIEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parsePI();
}

//  bool QXmlSimpleReaderPrivate::parseDoctype()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate12parseDoctypeEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseDoctype();
}

//  bool QXmlSimpleReaderPrivate::parseComment()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate12parseCommentEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseComment();
}

//  bool QXmlSimpleReaderPrivate::parseName()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate9parseNameEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseName();
}

//  bool QXmlSimpleReaderPrivate::parseNmtoken()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate12parseNmtokenEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseNmtoken();
}

//  bool QXmlSimpleReaderPrivate::parseAttribute()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate14parseAttributeEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseAttribute();
}

//  bool QXmlSimpleReaderPrivate::parseReference()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate14parseReferenceEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseReference();
}

//  bool QXmlSimpleReaderPrivate::parseExternalID()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate15parseExternalIDEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseExternalID();
}

//  bool QXmlSimpleReaderPrivate::parsePEReference()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate16parsePEReferenceEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parsePEReference();
}

//  bool QXmlSimpleReaderPrivate::parseMarkupdecl()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate15parseMarkupdeclEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseMarkupdecl();
}

//  bool QXmlSimpleReaderPrivate::parseAttlistDecl()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate16parseAttlistDeclEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseAttlistDecl();
}

//  bool QXmlSimpleReaderPrivate::parseAttType()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate12parseAttTypeEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseAttType();
}

//  bool QXmlSimpleReaderPrivate::parseAttValue()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate13parseAttValueEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseAttValue();
}

//  bool QXmlSimpleReaderPrivate::parseElementDecl()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate16parseElementDeclEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseElementDecl();
}

//  bool QXmlSimpleReaderPrivate::parseNotationDecl()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate17parseNotationDeclEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseNotationDecl();
}

//  bool QXmlSimpleReaderPrivate::parseChoiceSeq()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate14parseChoiceSeqEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseChoiceSeq();
}

//  bool QXmlSimpleReaderPrivate::parseEntityDecl()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate15parseEntityDeclEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseEntityDecl();
}

//  bool QXmlSimpleReaderPrivate::parseEntityValue()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate16parseEntityValueEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseEntityValue();
}

//  bool QXmlSimpleReaderPrivate::parseString()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QXmlSimpleReaderPrivate11parseStringEv(
    QXmlSimpleReaderPrivate *self) {
  return self->parseString();
}

//  reads the data member QMap<QString, QString>
//      QXmlSimpleReaderPrivate::parameterEntities
extern "C" Q_DECL_EXPORT
QMap<QString, QString> *ritual_get_23QXmlSimpleReaderPrivate17parameterEntities(
    QXmlSimpleReaderPrivate *self) {
  return &self->parameterEntities;
}

//  writes the data member QMap<QString, QString>
//      QXmlSimpleReaderPrivate::parameterEntities
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate17parameterEntities(
    QXmlSimpleReaderPrivate *self,
    const QMap<QString, QString> *value) {
  self->parameterEntities = *value;
}

//  reads the data member QMap<QString, QString>
//      QXmlSimpleReaderPrivate::entities
extern "C" Q_DECL_EXPORT
QMap<QString, QString> *ritual_get_23QXmlSimpleReaderPrivate8entities(
    QXmlSimpleReaderPrivate *self) {
  return &self->entities;
}

//  writes the data member QMap<QString, QString>
//      QXmlSimpleReaderPrivate::entities
extern "C" Q_DECL_EXPORT
void ritual_set_23QXmlSimpleReaderPrivate8entities(
    QXmlSimpleReaderPrivate *self,
    const QMap<QString, QString> *value) {
  self->entities = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QXmlSimpleReaderPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlSimpleReaderPrivate() {
  return new QMetaType(QMetaType::fromType<QXmlSimpleReaderPrivate>());
}
