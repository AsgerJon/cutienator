//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt's functions that belong to no class, of
//  QtCore: one ritual for each form.
#include <QtCore/qlogging.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qcoreapplication.h>
#include <atomic>
#include <cstdio>
#include <QtCore/qproperty.h>
#include <QtCore/qglobal.h>
#include <QtCore/qstring.h>
#include <QtCore/qlibraryinfo.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qtenvironmentvariables.h>
#include <QtCore/qbytearrayview.h>
#include <QtCore/qmath.h>
#include <QtCore/qnumeric.h>
#include <QtCore/qhashfunctions.h>
#include <QtCore/qtranslator.h>

//  void Qt::beginPropertyUpdateGroup()
extern "C" Q_DECL_EXPORT
void ritual_cute_begin_property_update_group() {
  Qt::beginPropertyUpdateGroup();
}

//  void Qt::endPropertyUpdateGroup()
extern "C" Q_DECL_EXPORT
void ritual_cute_end_property_update_group() {
  Qt::endPropertyUpdateGroup();
}

//  const char *qVersion()
extern "C" Q_DECL_EXPORT
QString *ritual_cute_q_version() {
  return new QString(QString::fromUtf8(qVersion()));
}

//  bool qSharedBuild()
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_shared_build() {
  return qSharedBuild();
}

//  QString qAppName()
extern "C" Q_DECL_EXPORT
QString *ritual_cute_q_app_name() {
  return new QString(qAppName());
}

//  void qDebug(const char *message, ...)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_debug(const char *message) {
  qDebug("%s", message);
}

//  void qInfo(const char *message, ...)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_info(const char *message) {
  qInfo("%s", message);
}

//  void qWarning(const char *message, ...)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_warning(const char *message) {
  qWarning("%s", message);
}

//  void qCritical(const char *message, ...)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_critical(const char *message) {
  qCritical("%s", message);
}

//  void qFatal(const char *message, ...)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_fatal(const char *message) {
  qFatal("%s", message);
}

//  qCDebug(category, const char *message, ...)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_c_debug(
    const QLoggingCategory *category,
    const char *message) {
  if (category->isDebugEnabled())
    QMessageLogger().debug(*category, "%s", message);
}

//  qCInfo(category, const char *message, ...)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_c_info(
    const QLoggingCategory *category,
    const char *message) {
  if (category->isInfoEnabled())
    QMessageLogger().info(*category, "%s", message);
}

//  qCWarning(category, const char *message, ...)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_c_warning(
    const QLoggingCategory *category,
    const char *message) {
  if (category->isWarningEnabled())
    QMessageLogger().warning(*category, "%s", message);
}

//  qCCritical(category, const char *message, ...)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_c_critical(
    const QLoggingCategory *category,
    const char *message) {
  if (category->isCriticalEnabled())
    QMessageLogger().critical(*category, "%s", message);
}

//  void qErrnoWarning(const char *message, ...)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_errno_warning_1(const char *message) {
  qErrnoWarning("%s", message);
}

//  void qErrnoWarning(int code, const char *message, ...)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_errno_warning_2(int code, const char *message) {
  qErrnoWarning(code, "%s", message);
}

//  void qSetMessagePattern(const QString &messagePattern)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_set_message_pattern(const QString *messagePattern) {
  qSetMessagePattern(*messagePattern);
}

//  QString qFormatLogMessage(QtMsgType type, const QMessageLogContext
//      &context, const QString &message)
extern "C" Q_DECL_EXPORT
QString *ritual_cute_q_format_log_message(
    int type,
    const QMessageLogContext *context,
    const QString *message) {
  return new QString(qFormatLogMessage(QtMsgType(type), *context, *message));
}

//  QString qEnvironmentVariable(const char *varName)
extern "C" Q_DECL_EXPORT
QString *ritual_cute_q_environment_variable_1(const char *varName) {
  return new QString(qEnvironmentVariable(varName));
}

//  QString qEnvironmentVariable(const char *varName, const QString
//      &defaultValue)
extern "C" Q_DECL_EXPORT
QString *ritual_cute_q_environment_variable_2(
    const char *varName,
    const QString *defaultValue) {
  return new QString(qEnvironmentVariable(varName, *defaultValue));
}

//  bool qEnvironmentVariableIsSet(const char *varName)
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_environment_variable_is_set(const char *varName) {
  return qEnvironmentVariableIsSet(varName);
}

//  bool qEnvironmentVariableIsEmpty(const char *varName)
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_environment_variable_is_empty(const char *varName) {
  return qEnvironmentVariableIsEmpty(varName);
}

//  int qEnvironmentVariableIntValue(const char *varName, bool *ok)
extern "C" Q_DECL_EXPORT
int ritual_cute_q_environment_variable_int_value(
    const char *varName,
    bool *ok) {
  return qEnvironmentVariableIntValue(varName, ok);
}

//  std::optional<qint64> qEnvironmentVariableIntegerValue(const char
//      *varName)
extern "C" Q_DECL_EXPORT
long long ritual_cute_q_environment_variable_integer_value(
    const char *varName,
    bool *ok) {
  const std::optional<qint64> found =
      qEnvironmentVariableIntegerValue(varName);
  *ok = found.has_value();
  return found.value_or(0);
}

//  QByteArray qgetenv(const char *varName)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_qgetenv(const char *varName) {
  return new QByteArray(qgetenv(varName));
}

//  bool qputenv(const char *varName, const QByteArray &value)
extern "C" Q_DECL_EXPORT
bool ritual_cute_qputenv(const char *varName, const QByteArray *value) {
  return qputenv(varName, *value);
}

//  bool qunsetenv(const char *varName)
extern "C" Q_DECL_EXPORT
bool ritual_cute_qunsetenv(const char *varName) {
  return qunsetenv(varName);
}

//  QByteArray qCompress(const QByteArray &data, int compressionLevel)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_q_compress(
    const QByteArray *data,
    int compressionLevel) {
  return new QByteArray(qCompress(*data, compressionLevel));
}

//  QByteArray qUncompress(const QByteArray &data)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_q_uncompress(const QByteArray *data) {
  return new QByteArray(qUncompress(*data));
}

//  quint16 qChecksum(QByteArrayView data, Qt::ChecksumType standard)
extern "C" Q_DECL_EXPORT
int ritual_cute_q_checksum(const QByteArrayView *data, int standard) {
  return qChecksum(*data, Qt::ChecksumType(standard));
}

//  qreal qSin(qreal)
extern "C" Q_DECL_EXPORT
double ritual_cute_q_sin(double v) {
  return qSin(v);
}

//  qreal qCos(qreal)
extern "C" Q_DECL_EXPORT
double ritual_cute_q_cos(double v) {
  return qCos(v);
}

//  qreal qTan(qreal)
extern "C" Q_DECL_EXPORT
double ritual_cute_q_tan(double v) {
  return qTan(v);
}

//  qreal qAsin(qreal)
extern "C" Q_DECL_EXPORT
double ritual_cute_q_asin(double v) {
  return qAsin(v);
}

//  qreal qAcos(qreal)
extern "C" Q_DECL_EXPORT
double ritual_cute_q_acos(double v) {
  return qAcos(v);
}

//  qreal qAtan(qreal)
extern "C" Q_DECL_EXPORT
double ritual_cute_q_atan(double v) {
  return qAtan(v);
}

//  qreal qAtan2(qreal, qreal)
extern "C" Q_DECL_EXPORT
double ritual_cute_q_atan2(double y, double x) {
  return qAtan2(y, x);
}

//  qreal qSqrt(qreal)
extern "C" Q_DECL_EXPORT
double ritual_cute_q_sqrt(double v) {
  return qSqrt(v);
}

//  qreal qLn(qreal)
extern "C" Q_DECL_EXPORT
double ritual_cute_q_ln(double v) {
  return qLn(v);
}

//  qreal qExp(qreal)
extern "C" Q_DECL_EXPORT
double ritual_cute_q_exp(double v) {
  return qExp(v);
}

//  qreal qPow(qreal, qreal)
extern "C" Q_DECL_EXPORT
double ritual_cute_q_pow(double x, double y) {
  return qPow(x, y);
}

//  qreal qFabs(qreal)
extern "C" Q_DECL_EXPORT
double ritual_cute_q_fabs(double v) {
  return qFabs(v);
}

//  qreal qFastSin(qreal)
extern "C" Q_DECL_EXPORT
double ritual_cute_q_fast_sin(double x) {
  return qFastSin(x);
}

//  qreal qFastCos(qreal)
extern "C" Q_DECL_EXPORT
double ritual_cute_q_fast_cos(double x) {
  return qFastCos(x);
}

//  qreal qDegreesToRadians(qreal)
extern "C" Q_DECL_EXPORT
double ritual_cute_q_degrees_to_radians(double degrees) {
  return qDegreesToRadians(degrees);
}

//  qreal qRadiansToDegrees(qreal)
extern "C" Q_DECL_EXPORT
double ritual_cute_q_radians_to_degrees(double radians) {
  return qRadiansToDegrees(radians);
}

//  qreal qHypot(qreal x, qreal y)
extern "C" Q_DECL_EXPORT
double ritual_cute_q_hypot_1(double x, double y) {
  return qHypot(x, y);
}

//  qreal qHypot(qreal x, qreal y, qreal z)
extern "C" Q_DECL_EXPORT
double ritual_cute_q_hypot_2(double x, double y, double z) {
  return qHypot(x, y, z);
}

//  int qCeil(qreal v)
extern "C" Q_DECL_EXPORT
int ritual_cute_q_ceil(double v) {
  return qCeil(v);
}

//  int qFloor(qreal v)
extern "C" Q_DECL_EXPORT
int ritual_cute_q_floor(double v) {
  return qFloor(v);
}

//  int qRound(double d)
extern "C" Q_DECL_EXPORT
int ritual_cute_q_round(double d) {
  return qRound(d);
}

//  qint64 qRound64(double d)
extern "C" Q_DECL_EXPORT
long long ritual_cute_q_round64(double d) {
  return qRound64(d);
}

//  quint64 qNextPowerOfTwo(quint64 v)
extern "C" Q_DECL_EXPORT
unsigned long long ritual_cute_q_next_power_of_two(unsigned long long v) {
  return qNextPowerOfTwo(static_cast<quint64>(v));
}

//  bool qFuzzyCompare(double p1, double p2)
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_fuzzy_compare(double p1, double p2) {
  return qFuzzyCompare(p1, p2);
}

//  bool qFuzzyIsNull(double d)
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_fuzzy_is_null(double d) {
  return qFuzzyIsNull(d);
}

//  bool qIsNull(double d)
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_is_null(double d) {
  return qIsNull(d);
}

//  bool qIsFinite(double d)
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_is_finite(double d) {
  return qIsFinite(d);
}

//  bool qIsInf(double d)
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_is_inf(double d) {
  return qIsInf(d);
}

//  bool qIsNaN(double d)
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_is_na_n(double d) {
  return qIsNaN(d);
}

//  double qInf()
extern "C" Q_DECL_EXPORT
double ritual_cute_q_inf() {
  return qInf();
}

//  double qQNaN()
extern "C" Q_DECL_EXPORT
double ritual_cute_q_q_na_n() {
  return qQNaN();
}

//  double qSNaN()
extern "C" Q_DECL_EXPORT
double ritual_cute_q_s_na_n() {
  return qSNaN();
}

//  int qFpClassify(double val)
extern "C" Q_DECL_EXPORT
int ritual_cute_q_fp_classify(double val) {
  return qFpClassify(val);
}

//  quint64 qFloatDistance(double a, double b)
extern "C" Q_DECL_EXPORT
unsigned long long ritual_cute_q_float_distance(double a, double b) {
  return qFloatDistance(a, b);
}

//  int qGlobalQHashSeed()
extern "C" Q_DECL_EXPORT
int ritual_cute_q_global_q_hash_seed() {
  QT_WARNING_PUSH
  QT_WARNING_DISABLE_DEPRECATED
  return qGlobalQHashSeed();
  QT_WARNING_POP
}

//  void qSetGlobalQHashSeed(int newSeed)
extern "C" Q_DECL_EXPORT
void ritual_cute_q_set_global_q_hash_seed(int newSeed) {
  QT_WARNING_PUSH
  QT_WARNING_DISABLE_DEPRECATED
  qSetGlobalQHashSeed(newSeed);
  QT_WARNING_POP
}

//  QString qtTrId(const char *id, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_cute_qt_tr_id(const char *id, int n) {
  return new QString(qtTrId(id, n));
}

//  QtMessageHandler qInstallMessageHandler(QtMessageHandler handler), for a
//      function of Python: Qt is handed the function of C++ below, which
//      calls Python's as long as there is one. The texts are good for the
//      length of the call.
typedef void (*CuteMessageCall)(
    int type, const char *file, int line, const char *function,
    const char *category, const char *message, long long size);
static std::atomic<CuteMessageCall> cuteMessageCall{nullptr};

static void cuteTakeMessage(
    QtMsgType type,
    const QMessageLogContext &context,
    const QString &message) {
  const CuteMessageCall call = cuteMessageCall.load();
  if (!call) {
    //  Taken away while Qt was on its way here: written as Qt would.
    const QByteArray line =
        qFormatLogMessage(type, context, message).toLocal8Bit();
    std::fprintf(stderr, "%s\n", line.constData());
    return;
  }
  const QByteArray text = message.toUtf8();
  call(int(type), context.file, context.line, context.function,
       context.category, text.constData(), text.size());
}

extern "C" Q_DECL_EXPORT
void ritual_cute_q_install_message_handler(void *call) {
  cuteMessageCall.store(reinterpret_cast<CuteMessageCall>(call));
  qInstallMessageHandler(call ? &cuteTakeMessage : nullptr);
}

//  void qAddPostRoutine(QtCleanUpFunction p), for functions of Python: Qt
//      is handed the function of C++ below once, and it calls Python's,
//      which runs every function a program added.
typedef void (*CutePostCall)();
static std::atomic<CutePostCall> cutePostCall{nullptr};

static void cuteRunPost() {
  if (const CutePostCall call = cutePostCall.load()) call();
}

extern "C" Q_DECL_EXPORT
void ritual_cute_q_add_post_routine(void *call) {
  qRemovePostRoutine(&cuteRunPost);
  cutePostCall.store(reinterpret_cast<CutePostCall>(call));
  if (call) qAddPostRoutine(&cuteRunPost);
}

#include <QtCore/qdebug.h>
#include <QtCore/qtextstream.h>
#include <cstring>

//  Qt's functions put into a QTextStream, by their names.
static QTextStreamFunction cuteTextStreamFunction(const char *name) {
  static const struct {
    const char *name;
    QTextStreamFunction function;
  } known[] = {
      {"bin", &Qt::bin},
      {"oct", &Qt::oct},
      {"dec", &Qt::dec},
      {"hex", &Qt::hex},
      {"showbase", &Qt::showbase},
      {"forcesign", &Qt::forcesign},
      {"forcepoint", &Qt::forcepoint},
      {"noshowbase", &Qt::noshowbase},
      {"noforcesign", &Qt::noforcesign},
      {"noforcepoint", &Qt::noforcepoint},
      {"uppercasebase", &Qt::uppercasebase},
      {"uppercasedigits", &Qt::uppercasedigits},
      {"lowercasebase", &Qt::lowercasebase},
      {"lowercasedigits", &Qt::lowercasedigits},
      {"fixed", &Qt::fixed},
      {"scientific", &Qt::scientific},
      {"left", &Qt::left},
      {"right", &Qt::right},
      {"center", &Qt::center},
      {"endl", &Qt::endl},
      {"flush", &Qt::flush},
      {"reset", &Qt::reset},
      {"bom", &Qt::bom},
      {"ws", &Qt::ws},
  };
  for (const auto &one : known) {
    if (!std::strcmp(one.name, name)) {
      return one.function;
    }
  }
  qFatal("no function of a QTextStream named %s here", name);
}

//  QTextStream &operator<<(QTextStream &s, QTextStreamFunction f)
extern "C" Q_DECL_EXPORT
void ritual_cute_text_stream_function(QTextStream *s, const char *name) {
  *s << cuteTextStreamFunction(name);
}

//  QDebug &QDebug::operator<<(QTextStreamFunction f)
extern "C" Q_DECL_EXPORT
void ritual_cute_debug_text_stream_function(
    QDebug *self,
    const char *name) {
  *self << cuteTextStreamFunction(name);
}
