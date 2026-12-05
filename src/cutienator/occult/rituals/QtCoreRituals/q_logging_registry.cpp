//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qloggingregistry_p.h, Qt 6.12.0. Changes
//  made here are lost.
//  Edited by hand 2026-12-05: the copied loadRulesFromFile is no
//  longer kept to Linux, so the copied initializeRules and its ritual
//  ritual_ZN16QLoggingRegistry15initializeRulesEv stand on macOS and
//  Windows too (Qt exports initializeRules only in test builds).
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qloggingregistry_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qloggingregistry_p.h>
#include <QtCore/qfile.h>
#include <QtCore/qlibraryinfo.h>
#include <QtCore/private/qlocking_p.h>
#include <QtCore/qscopedvaluerollback.h>
#include <QtCore/qstandardpaths.h>
#include <QtCore/qstringtokenizer.h>
#include <QtCore/qdir.h>
#include <QtCore/qcoreapplication.h>
#include <qplatformdefs.h>
#if QT_CONFIG(settings)
#include <QtCore/qsettings.h>
#include <QtCore/private/qsettings_p.h>
#endif
#include <QtCore/qsettings.h>
#include <QtCore/private/qsettings_p.h>
#include <QtCore/qcache.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qdatastream.h>
#include <QtCore/qdir.h>
#include <QtCore/qfile.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qlibraryinfo.h>
#include <QtCore/private/qlocking_p.h>
#include <QtCore/qmutex.h>
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtCore/qstandardpaths.h>
#include <QtCore/private/qstringconverter_p.h>
#include <QtCore/qtemporaryfile.h>
#include <QtCore/private/qtools_p.h>
#ifndef QT_BOOTSTRAPPED
#include <QtCore/qsavefile.h>
#include <QtCore/qlockfile.h>
#endif
#ifdef Q_OS_VXWORKS
#  include <ioLib.h>
#endif
#include <algorithm>
#include <stdlib.h>
#ifdef Q_OS_WIN
#  include <QtCore/qt_windows.h>
#  include <shlobj.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/corelib/io/qloggingregistry.cpp, line 24, as local:qloggingregistry.cpp:debugMsg
#define debugMsg QMessageLogger(QT_MESSAGELOG_FILE, QT_MESSAGELOG_LINE, QT_MESSAGELOG_FUNC, "qt.core.logging").debug

//  from src/corelib/io/qloggingregistry.cpp, line 26, as local:qloggingregistry.cpp:registryMsg
#define registryMsg QMessageLogger(QT_MESSAGELOG_FILE, QT_MESSAGELOG_LINE, QT_MESSAGELOG_FUNC, "_logging_categories").debug

//  from src/corelib/io/qloggingregistry.cpp, line 282, as local:qloggingregistry.cpp:qtLoggingDebug
static bool qtLoggingDebug()
{
    static const bool debugEnv = [] {
        bool debug = qEnvironmentVariableIsSet("QT_LOGGING_DEBUG");
        if (debug)
            debugMsg("QT_LOGGING_DEBUG environment variable is set.");
        return debug;
    }();
    return Q_UNLIKELY(debugEnv);
}

//  from src/corelib/io/qloggingregistry.cpp, line 57, as _ZNK12QLoggingRule4passE13QLatin1String9QtMsgType
inline int QLoggingRule::pass(QLatin1StringView cat, QtMsgType msgType) const
{
    // check message type
    if (messageType > -1 && messageType != msgType)
        return 0;

    if (flags == FullText) {
        // full match
        if (category == cat)
            return (enabled ? 1 : -1);
        else
            return 0;
    }

    const qsizetype idx = cat.indexOf(category);
    if (idx >= 0) {
        if (flags == MidFilter) {
            // matches somewhere
            return (enabled ? 1 : -1);
        } else if (flags == LeftFilter) {
            // matches left
            if (idx == 0)
                return (enabled ? 1 : -1);
        } else if (flags == RightFilter) {
            // matches right
            if (idx == (cat.size() - category.size()))
                return (enabled ? 1 : -1);
        }
    }
    return 0;
}

//  from src/corelib/io/qloggingregistry.cpp, line 392, as _ZN16QLoggingRegistry16registerCategoryEP16QLoggingCategory9QtMsgType
inline void QLoggingRegistry::registerCategory(QLoggingCategory *cat, QtMsgType enableForLevel)
{
    const auto locker = qt_scoped_lock(registryMutex);

    auto r = categories.tryEmplace(cat, enableForLevel);
    if (r.inserted) {
        // new entry
        (*categoryFilter)(cat);
    }
}

//  from src/corelib/io/qloggingregistry.cpp, line 407, as _ZN16QLoggingRegistry18unregisterCategoryEP16QLoggingCategory
inline void QLoggingRegistry::unregisterCategory(QLoggingCategory *cat)
{
    const auto locker = qt_scoped_lock(registryMutex);
    categories.remove(cat);
}

//  from src/corelib/io/qloggingregistry.cpp, line 463, as _ZN16QLoggingRegistry13installFilterEPFvP16QLoggingCategoryE
inline QLoggingCategory::CategoryFilter
QLoggingRegistry::installFilter(QLoggingCategory::CategoryFilter filter)
{
    const auto locker = qt_scoped_lock(registryMutex);

    if (!filter)
        filter = defaultCategoryFilter;

    QLoggingCategory::CategoryFilter old = categoryFilter;
    categoryFilter = filter;

    updateRules();

    return old;
}

//  from src/corelib/io/qloggingregistry.cpp, line 453, as _ZN16QLoggingRegistry11updateRulesEv
inline void QLoggingRegistry::updateRules()
{
    for (auto it = categories.keyBegin(), end = categories.keyEnd(); it != end; ++it)
        (*categoryFilter)(*it);
}

//  from src/corelib/io/qloggingregistry.cpp, line 506, as _ZN16QLoggingRegistry21defaultCategoryFilterEP16QLoggingCategory
inline void QLoggingRegistry::defaultCategoryFilter(QLoggingCategory *cat)
{
    const QLoggingRegistry *reg = self;
    Q_ASSERT(reg->categories.contains(cat));
    QtMsgType enableForLevel = reg->categories.value(cat);

    // NB: note that the numeric values of the Qt*Msg constants are
    //     not in severity order.
    bool debug = (enableForLevel == QtDebugMsg);
    bool info = debug || (enableForLevel == QtInfoMsg);
    bool warning = info || (enableForLevel == QtWarningMsg);
    bool critical = warning || (enableForLevel == QtCriticalMsg);

    // hard-wired implementation of
    //   qt.*.debug=false
    //   qt.debug=false
    if (const char *categoryName = cat->categoryName()) {
        // == "qt" or startsWith("qt.")
        if (strcmp(categoryName, "qt") == 0) {
            debug = false;
        } else if (strncmp(categoryName, "qt.", 3) == 0) {
            // may be overridden
            auto it = reg->qtCategoryEnvironmentOverrides.find(categoryName);
            if (it == reg->qtCategoryEnvironmentOverrides.end())
                debug = false;
            else
                debug = qEnvironmentVariableIntValue(it->second);
        }
    }

    const auto categoryName = QLatin1StringView(cat->categoryName());

    for (const auto &ruleSet : reg->ruleSets) {
        for (const auto &rule : ruleSet) {
            int filterpass = rule.pass(categoryName, QtDebugMsg);
            if (filterpass != 0)
                debug = (filterpass > 0);
            filterpass = rule.pass(categoryName, QtInfoMsg);
            if (filterpass != 0)
                info = (filterpass > 0);
            filterpass = rule.pass(categoryName, QtWarningMsg);
            if (filterpass != 0)
                warning = (filterpass > 0);
            filterpass = rule.pass(categoryName, QtCriticalMsg);
            if (filterpass != 0)
                critical = (filterpass > 0);
        }
    }

    cat->setEnabled(QtDebugMsg, debug);
    cat->setEnabled(QtInfoMsg, info);
    cat->setEnabled(QtWarningMsg, warning);
    cat->setEnabled(QtCriticalMsg, critical);

    for (const auto &ruleSet : reg->ruleSets) {
        for (const auto &rule : ruleSet) {
            // this must be an exact match
            if (rule.messageType != QtDebugMsg && rule.flags != QLoggingRule::FullText)
                continue;
            if (rule.category != "_logging_categories"_L1)
                continue;
            if (rule.enabled) {
                registryMsg("CATEGORY:%s %d %d %d %d",
                    cat->categoryName(),
                    cat->isDebugEnabled(),
                    cat->isWarningEnabled(),
                    cat->isCriticalEnabled(),
                    cat->isInfoEnabled()
                );
            }
            break;
        }
    }
}

//  from src/corelib/io/qloggingregistry.cpp, line 25, as local:qloggingregistry.cpp:warnMsg
#define warnMsg QMessageLogger(QT_MESSAGELOG_FILE, QT_MESSAGELOG_LINE, QT_MESSAGELOG_FUNC, "qt.core.logging").warning

//  from src/corelib/io/qloggingregistry.cpp, line 293, as local:qloggingregistry.cpp:loadRulesFromFile
//  Edited by hand 2026-12-05: Qt compiles this function on every
//  system (its own '#ifdef Q_OS_WIN' inside picks the way to open the
//  file), so the Linux-only wrap around it is taken away. It reads
//  errno, so <cerrno> is pulled in for every system.
#include <cerrno>
static QList<QLoggingRule> loadRulesFromFile(const QString &filePath)
{
    Q_ASSERT(!filePath.isEmpty());
    if (qtLoggingDebug()) {
        debugMsg("Checking \"%s\" for rules",
                 QDir::toNativeSeparators(filePath).toUtf8().constData());
    }

    // We bypass QFile here because QFile is a QObject.
    if (Q_UNLIKELY(filePath.at(0) == u':')) {
        if (qtLoggingDebug()) {
            warnMsg("Attempted to load config rules from Qt resource path \"%ls\"",
                    qUtf16Printable(filePath));
        }
        return {};
    }

#ifdef Q_OS_WIN
    // text mode: let the runtime do CRLF translation
    FILE *f = _wfopen(reinterpret_cast<const wchar_t *>(filePath.constBegin()), L"rtN");
#else
    FILE *f = QT_FOPEN(QFile::encodeName(filePath).constBegin(), "re");
#endif
    if (f) {
        QLoggingSettingsParser parser;
        parser.setContent(f);
        fclose(f);
        if (qtLoggingDebug())
            debugMsg("Loaded %td rules from \"%ls\"", static_cast<ptrdiff_t>(parser.rules().size()),
                     qUtf16Printable(filePath));
        return parser.rules();
    } else if (int err = errno; err != ENOENT) {
        warnMsg("Failed to load file \"%ls\": %ls", qUtf16Printable(filePath),
                qUtf16Printable(qt_error_string(err)));
    }
    return QList<QLoggingRule>();
}

//  from src/corelib/io/qloggingregistry.cpp, line 157, as _ZN22QLoggingSettingsParser10setContentE11QStringViewDs
inline void QLoggingSettingsParser::setContent(QStringView content, char16_t separator)
{
    _rules.clear();
    for (auto line : qTokenize(content, separator))
        parseNextLine(line);
}

//  from src/corelib/io/qloggingregistry.cpp, line 168, as _ZN22QLoggingSettingsParser10setContentEP8_IO_FILE
inline void QLoggingSettingsParser::setContent(FILE *stream)
{
    _rules.clear();

    constexpr size_t ChunkSize = 240;
    QByteArray buffer(ChunkSize, Qt::Uninitialized);
    auto readline = [&](FILE *stream) {
        // Read one line into the buffer

        // fgets() always writes the terminating null into the buffer, so we'll
        // allow it to write to the QByteArray's null (thus the off by 1).
        Q_ASSERT(buffer.size() + 1 == int(buffer.size() + 1));
        char *s = fgets(buffer.begin(), int(buffer.size() + 1), stream);
        if (!s)
            return QByteArrayView{};

        qsizetype len = strlen(s);
        while (len == buffer.size()) {
            // need to grow the buffer
            buffer.resizeForOverwrite(buffer.size() + ChunkSize);
            s = fgets(buffer.end() - ChunkSize, ChunkSize + 1, stream);
            if (!s)
                break;
            len += strlen(s);
        }
        QByteArrayView result(buffer.constBegin(), len);
        if (result.endsWith('\n'))
            result.chop(1);
        return result;
    };

    QByteArrayView line;
    while (!(line = readline(stream)).isNull())
        parseNextLine(QString::fromUtf8(line));
}

//  from src/corelib/io/qloggingregistry.cpp, line 209, as _ZN22QLoggingSettingsParser13parseNextLineE11QStringView
inline void QLoggingSettingsParser::parseNextLine(QStringView line)
{
    // Remove whitespace at start and end of line:
    line = line.trimmed();

    // comment
    if (line.startsWith(u';'))
        return;

    if (line.startsWith(u'[') && line.endsWith(u']')) {
        // new section
        auto sectionName = line.mid(1).chopped(1).trimmed();
        m_inRulesSection = sectionName.compare("rules"_L1, Qt::CaseInsensitive) == 0;
        return;
    }

    if (m_inRulesSection) {
        const qsizetype equalPos = line.indexOf(u'=');
        if (equalPos != -1) {
            if (line.lastIndexOf(u'=') == equalPos) {
                const auto key = line.left(equalPos).trimmed();
#if QT_CONFIG(settings)
                QString tmp;
                QSettingsPrivate::iniUnescapedKey(key.toUtf8(), tmp);
                QStringView pattern = qToStringViewIgnoringNull(tmp);
#else
                QStringView pattern = key;
#endif
                const auto valueStr = line.mid(equalPos + 1).trimmed();
                int value = -1;
                if (valueStr == "true"_L1)
                    value = 1;
                else if (valueStr == "false"_L1)
                    value = 0;
                QLoggingRule rule(pattern, (value == 1));
                if (rule.flags != 0 && (value != -1))
                    _rules.append(std::move(rule));
                else
                    warnMsg("Ignoring malformed logging rule: '%s'", line.toUtf8().constData());
            } else {
                warnMsg("Ignoring malformed logging rule: '%s'", line.toUtf8().constData());
            }
        }
    }
}

//  from src/corelib/io/qloggingregistry.cpp, line 47, as _ZN12QLoggingRuleC1E11QStringViewb
inline QLoggingRule::QLoggingRule(QStringView pattern, bool enabled) : enabled(enabled)
{
    parse(pattern);
}

//  from src/corelib/io/qsettings.cpp, line 526, as _ZN16QSettingsPrivate15iniUnescapedKeyE14QByteArrayViewR7QString
inline bool QSettingsPrivate::iniUnescapedKey(QByteArrayView key, QString &result)
{
    const QString decoded = QString::fromUtf8(key);
    const qsizetype size = decoded.size();
    result.reserve(result.size() + size);
    qsizetype i = 0;
    bool lowercaseOnly = true;
    while (i < size) {
        char16_t ch = decoded.at(i).unicode();

        if (ch == '\\') {
            result += u'/';
            ++i;
            continue;
        }

        if (ch != '%' || i == size - 1) {
            QChar qch(ch);
            if (qch.isUpper())
                lowercaseOnly = false;
            result += qch;
            ++i;
            continue;
        }

        int numDigits = 2;
        qsizetype firstDigitPos = i + 1;

        ch = decoded.at(i + 1).unicode();
        if (ch == 'U') {
            ++firstDigitPos;
            numDigits = 4;
        }

        if (firstDigitPos + numDigits > size) {
            result += u'%';
            ++i;
            continue;
        }

        bool ok;
        ch = QStringView(decoded).sliced(firstDigitPos, numDigits).toUShort(&ok, 16);
        if (!ok) {
            result += u'%';
            ++i;
            continue;
        }

        QChar qch(ch);
        if (qch.isUpper())
            lowercaseOnly = false;
        result += qch;
        i = firstDigitPos + numDigits;
    }
    return lowercaseOnly;
}

//  from src/corelib/io/qloggingregistry.cpp, line 98, as _ZN12QLoggingRule5parseE11QStringView
inline void QLoggingRule::parse(QStringView pattern)
{
    QStringView p;

    // strip trailing ".messagetype"
    if (pattern.endsWith(".debug"_L1)) {
        p = pattern.chopped(6); // strlen(".debug")
        messageType = QtDebugMsg;
    } else if (pattern.endsWith(".info"_L1)) {
        p = pattern.chopped(5); // strlen(".info")
        messageType = QtInfoMsg;
    } else if (pattern.endsWith(".warning"_L1)) {
        p = pattern.chopped(8); // strlen(".warning")
        messageType = QtWarningMsg;
    } else if (pattern.endsWith(".critical"_L1)) {
        p = pattern.chopped(9); // strlen(".critical")
        messageType = QtCriticalMsg;
    } else {
        p = pattern;
    }

    const QChar asterisk = u'*';
    if (!p.contains(asterisk)) {
        flags = FullText;
    } else {
        if (p.endsWith(asterisk)) {
            flags |= LeftFilter;
            p = p.chopped(1);
        }
        if (p.startsWith(asterisk)) {
            flags |= RightFilter;
            p = p.mid(1);
        }
        if (p.contains(asterisk)) // '*' only supported at start/end
            flags = PatternFlags();
    }

    category = p.toString();
}

//  from src/corelib/io/qloggingregistry.cpp, line 336, as _ZN16QLoggingRegistry15initializeRulesEv
inline void QLoggingRegistry::initializeRules()
{
    if (qtLoggingDebug()) {
        debugMsg("Initializing the rules database ...");
        debugMsg("Checking %s environment variable", "QT_LOGGING_CONF");
    }
    QList<QLoggingRule> er, qr, cr;
    // get rules from environment
    if (QString rulesFilePath = qEnvironmentVariable("QT_LOGGING_CONF"); !rulesFilePath.isEmpty())
        er = loadRulesFromFile(rulesFilePath);

    if (qtLoggingDebug())
        debugMsg("Checking %s environment variable", "QT_LOGGING_RULES");

    const QString rulesSrc = qEnvironmentVariable("QT_LOGGING_RULES");
    if (!rulesSrc.isEmpty()) {
        QLoggingSettingsParser parser;
        parser.setImplicitRulesSection(true);
        parser.setContent(rulesSrc, u';');

        if (qtLoggingDebug())
            debugMsg("Loaded %td rules", static_cast<ptrdiff_t>(parser.rules().size()));

        er += parser.rules();
    }

    const QString configFileName = u"QtProject/qtlogging.ini"_s;
    QStringView baseConfigFileName = QStringView(configFileName).sliced(strlen("QtProject"));
    Q_ASSERT(baseConfigFileName.startsWith(u'/'));

    // get rules from Qt data configuration path
    qr = loadRulesFromFile(QLibraryInfo::path(QLibraryInfo::DataPath) + baseConfigFileName);

    // get rules from user's/system configuration
    // locateAll() returns the user's file (most overriding) first
    const QStringList configPaths =
            QStandardPaths::locateAll(QStandardPaths::GenericConfigLocation, configFileName);
    for (qsizetype i = configPaths.size(); i > 0; --i)
        cr += loadRulesFromFile(configPaths[i - 1]);

    const QMutexLocker locker(&registryMutex);

    ruleSets[EnvironmentRules] = std::move(er);
    ruleSets[QtConfigRules] = std::move(qr);
    ruleSets[ConfigRules] = std::move(cr);

    if (!ruleSets[EnvironmentRules].isEmpty() || !ruleSets[QtConfigRules].isEmpty() || !ruleSets[ConfigRules].isEmpty())
        updateRules();
}

//  from src/corelib/io/qloggingregistry.cpp, line 431, as _ZN16QLoggingRegistry11setApiRulesERK7QString
inline void QLoggingRegistry::setApiRules(const QString &content)
{
    QLoggingSettingsParser parser;
    parser.setImplicitRulesSection(true);
    parser.setContent(content);

    if (qtLoggingDebug())
        debugMsg("Loading logging rules set by QLoggingCategory::setFilterRules ...");

    const QMutexLocker locker(&registryMutex);

    ruleSets[ApiRules] = parser.rules();

    updateRules();
}
//  -----------------------------------------------------------------------

//  void QLoggingRegistry::registerCategory(QLoggingCategory *category,
//      QtMsgType enableForLevel)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QLoggingRegistry16registerCategoryEP16QLoggingCategory9QtMsgType(
    QLoggingRegistry *self,
    QLoggingCategory *category,
    QtMsgType enableForLevel) {
  self->registerCategory(category, enableForLevel);
}

//  void QLoggingRegistry::unregisterCategory(QLoggingCategory *category)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QLoggingRegistry18unregisterCategoryEP16QLoggingCategory(
    QLoggingRegistry *self,
    QLoggingCategory *category) {
  self->unregisterCategory(category);
}

//  void QLoggingRegistry::registerEnvironmentOverrideForCategory(const char
//      *categoryName, const char *environment)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QLoggingRegistry38registerEnvironmentOverrideForCategoryEPKcS1_(
    QLoggingRegistry *self,
    const char *categoryName,
    const char *environment) {
  self->registerEnvironmentOverrideForCategory(categoryName, environment);
}

//  QLoggingCategory::CategoryFilter
//      QLoggingRegistry::installFilter(QLoggingCategory::CategoryFilter
//      filter)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QLoggingRegistry13installFilterEPFvP16QLoggingCategoryE(
    QLoggingRegistry *self,
    void *filter) {
  return reinterpret_cast<void *>(
      self->installFilter(
          reinterpret_cast<QLoggingCategory::CategoryFilter>(filter)));
}

//  QLoggingRegistry *QLoggingRegistry::instance()
extern "C" Q_DECL_EXPORT
QLoggingRegistry *ritual_ZN16QLoggingRegistry8instanceEv() {
  return QLoggingRegistry::instance();
}

//  void QLoggingRegistry::updateRules()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QLoggingRegistry11updateRulesEv(QLoggingRegistry *self) {
  self->updateRules();
}

//  void QLoggingRegistry::defaultCategoryFilter(QLoggingCategory *category)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QLoggingRegistry21defaultCategoryFilterEP16QLoggingCategory(
    QLoggingCategory *category) {
  QLoggingRegistry::defaultCategoryFilter(category);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QLoggingCategory::CategoryFilter
//      QLoggingRegistry::categoryFilter
extern "C" Q_DECL_EXPORT
void *ritual_get_16QLoggingRegistry14categoryFilter(QLoggingRegistry *self) {
  return reinterpret_cast<void *>(self->categoryFilter);
}

//  writes the data member QLoggingCategory::CategoryFilter
//      QLoggingRegistry::categoryFilter
extern "C" Q_DECL_EXPORT
void ritual_set_16QLoggingRegistry14categoryFilter(
    QLoggingRegistry *self,
    void *value) {
  self->categoryFilter = reinterpret_cast<QLoggingCategory::CategoryFilter>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qstring.h>

//  void QLoggingRegistry::initializeRules()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QLoggingRegistry15initializeRulesEv(QLoggingRegistry *self) {
  self->initializeRules();
}

//  void QLoggingRegistry::setApiRules(const QString &content)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QLoggingRegistry11setApiRulesERK7QString(
    QLoggingRegistry *self,
    const QString *content) {
  self->setApiRules(*content);
}
