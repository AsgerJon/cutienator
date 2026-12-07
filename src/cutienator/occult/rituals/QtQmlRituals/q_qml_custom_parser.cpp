//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlcustomparser_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlcustomparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/qqmlerror.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4compileddata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QQmlCustomParser that Python can take functions over in. Every QQmlCustomParser
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQmlCustomParserCall0)(const void *, const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *, const QList<const QV4::CompiledData::Binding *> *, int *);
typedef void (*CuteQQmlCustomParserCall1)(const void *, QObject *, const QQmlRefPointer<QV4::ExecutableCompilationUnit> *, const QList<const QV4::CompiledData::Binding *> *, int *);
class CuteQQmlCustomParser : public QQmlCustomParser {
public:
  using QQmlCustomParser::QQmlCustomParser;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQmlCustomParser14verifyBindingsERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEERK5QListIPKNS2_7BindingEE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlCustomParser13applyBindingsEP7QObjectRK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEERK5QListIPKNS3_12CompiledData7BindingEE")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  void QQmlCustomParser::verifyBindings(const
  //      QQmlRefPointer<QV4::CompiledData::CompilationUnit> &a0, const
  //      QList<const QV4::CompiledData::Binding *> &a1)
  void verifyBindings(
      const QQmlRefPointer<QV4::CompiledData::CompilationUnit> &a0,
      const QList<const QV4::CompiledData::Binding *> &a1) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlCustomParserCall0 cuteCall = reinterpret_cast<CuteQQmlCustomParserCall0>(taken[0]);
      cuteCall(this, &a0, &a1, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QQmlCustomParser::applyBindings(QObject *a0, const
  //      QQmlRefPointer<QV4::ExecutableCompilationUnit> &a1, const
  //      QList<const QV4::CompiledData::Binding *> &a2)
  void applyBindings(
      QObject *a0,
      const QQmlRefPointer<QV4::ExecutableCompilationUnit> &a1,
      const QList<const QV4::CompiledData::Binding *> &a2) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQmlCustomParserCall1 cuteCall = reinterpret_cast<CuteQQmlCustomParserCall1>(taken[1]);
      cuteCall(this, a0, &a1, &a2, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QQmlCustomParser::~QQmlCustomParser()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlCustomParserD1Ev(QQmlCustomParser *self) {
  delete self;
}

//  void QQmlCustomParser::clearErrors()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlCustomParser11clearErrorsEv(QQmlCustomParser *self) {
  self->clearErrors();
}

//  Flags QQmlCustomParser::flags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQmlCustomParser5flagsEv(const QQmlCustomParser *self) {
  return static_cast<int>(self->flags().toInt());
}

//  void QQmlCustomParser::verifyBindings(const
//      QQmlRefPointer<QV4::CompiledData::CompilationUnit> &a0, const
//      QList<const QV4::CompiledData::Binding *> &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlCustomParser14verifyBindingsERK14QQmlRefPointerIN3QV412CompiledData15CompilationUnitEERK5QListIPKNS2_7BindingEE(
    QQmlCustomParser *self,
    const QQmlRefPointer<QV4::CompiledData::CompilationUnit> *a0,
    const QList<const QV4::CompiledData::Binding *> *a1) {
  self->verifyBindings(*a0, *a1);
}

//  void QQmlCustomParser::applyBindings(QObject *a0, const
//      QQmlRefPointer<QV4::ExecutableCompilationUnit> &a1, const QList<const
//      QV4::CompiledData::Binding *> &a2)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlCustomParser13applyBindingsEP7QObjectRK14QQmlRefPointerIN3QV425ExecutableCompilationUnitEERK5QListIPKNS3_12CompiledData7BindingEE(
    QQmlCustomParser *self,
    QObject *a0,
    const QQmlRefPointer<QV4::ExecutableCompilationUnit> *a1,
    const QList<const QV4::CompiledData::Binding *> *a2) {
  self->applyBindings(a0, *a1, *a2);
}

//  QList<QQmlError> QQmlCustomParser::errors() const
extern "C" Q_DECL_EXPORT
QList<QQmlError> *ritual_ZNK16QQmlCustomParser6errorsEv(
    const QQmlCustomParser *self) {
  return new QList<QQmlError>(self->errors());
}

//  void QQmlCustomParser::error(const QV4::CompiledData::Binding *binding,
//      const QString &description)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlCustomParser5errorEPKN3QV412CompiledData7BindingERK7QString(
    QQmlCustomParser *self,
    const QV4::CompiledData::Binding *binding,
    const QString *description) {
  self->error(binding, *description);
}

//  void QQmlCustomParser::error(const QV4::CompiledData::Object *object,
//      const QString &description)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlCustomParser5errorEPKN3QV412CompiledData6ObjectERK7QString(
    QQmlCustomParser *self,
    const QV4::CompiledData::Object *object,
    const QString *description) {
  self->error(object, *description);
}

//  void QQmlCustomParser::error(const QV4::CompiledData::Location &location,
//      const QString &description)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlCustomParser5errorERKN3QV412CompiledData8LocationERK7QString(
    QQmlCustomParser *self,
    const QV4::CompiledData::Location *location,
    const QString *description) {
  self->error(*location, *description);
}

//  int QQmlCustomParser::evaluateEnum(const QString &a0, bool *ok) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQmlCustomParser12evaluateEnumERK7QStringPb(
    const QQmlCustomParser *self,
    const QString *a0,
    bool *ok) {
  return self->evaluateEnum(*a0, ok);
}

//  const QMetaObject *QQmlCustomParser::resolveType(const QString &a0) const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QQmlCustomParser11resolveTypeERK7QString(
    const QQmlCustomParser *self,
    const QString *a0) {
  return self->resolveType(*a0);
}

//  QQmlTypeLoader *QQmlCustomParser::typeLoader() const
extern "C" Q_DECL_EXPORT
QQmlTypeLoader *ritual_ZNK16QQmlCustomParser10typeLoaderEv(
    const QQmlCustomParser *self) {
  return self->typeLoader();
}

//  QHash<int, QQmlCustomParser *>: QHash<int, QQmlCustomParser *>()
extern "C" Q_DECL_EXPORT
QHash<int, QQmlCustomParser *> *ritual_map_make_QHash_int_QQmlCustomParser_ptr() {
  return new QHash<int, QQmlCustomParser *>();
}

//  QHash<int, QQmlCustomParser *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_int_QQmlCustomParser_ptr(
    QHash<int, QQmlCustomParser *> *self,
    int key,
    QQmlCustomParser *value) {
  self->insert(key, value);
}

//  QHash<int, QQmlCustomParser *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_int_QQmlCustomParser_ptr(
    const QHash<int, QQmlCustomParser *> *self) {
  return self->size();
}

//  QHash<int, QQmlCustomParser *>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QHash_int_QQmlCustomParser_ptr(
    const QHash<int, QQmlCustomParser *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<int, QQmlCustomParser *>: the value at a place
extern "C" Q_DECL_EXPORT
QQmlCustomParser *ritual_map_value_QHash_int_QQmlCustomParser_ptr(
    const QHash<int, QQmlCustomParser *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<int, QQmlCustomParser *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_int_QQmlCustomParser_ptr(
    const QHash<int, QQmlCustomParser *> *self,
    int key) {
  return self->contains(key);
}

//  QHash<int, QQmlCustomParser *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QQmlCustomParser *ritual_map_get_QHash_int_QQmlCustomParser_ptr(
    const QHash<int, QQmlCustomParser *> *self,
    int key) {
  return self->value(key);
}

//  QHash<int, QQmlCustomParser *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_int_QQmlCustomParser_ptr(
    QHash<int, QQmlCustomParser *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QList<QQmlError> QQmlCustomParser::exceptions
extern "C" Q_DECL_EXPORT
QList<QQmlError> *ritual_get_16QQmlCustomParser10exceptions(
    QQmlCustomParser *self) {
  return &self->exceptions;
}

//  writes the data member QList<QQmlError> QQmlCustomParser::exceptions
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlCustomParser10exceptions(
    QQmlCustomParser *self,
    const QList<QQmlError> *value) {
  self->exceptions = *value;
}

//  reads the data member QQmlEnginePrivate * QQmlCustomParser::engine
extern "C" Q_DECL_EXPORT
QQmlEnginePrivate *ritual_get_16QQmlCustomParser6engine(
    QQmlCustomParser *self) {
  return self->engine;
}

//  writes the data member QQmlEnginePrivate * QQmlCustomParser::engine
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlCustomParser6engine(
    QQmlCustomParser *self,
    QQmlEnginePrivate *value) {
  self->engine = value;
}

//  reads the data member const QQmlPropertyValidator *
//      QQmlCustomParser::validator
extern "C" Q_DECL_EXPORT
const QQmlPropertyValidator *ritual_get_16QQmlCustomParser9validator(
    QQmlCustomParser *self) {
  return self->validator;
}

//  writes the data member const QQmlPropertyValidator *
//      QQmlCustomParser::validator
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlCustomParser9validator(
    QQmlCustomParser *self,
    const QQmlPropertyValidator *value) {
  self->validator = value;
}

//  reads the data member Flags QQmlCustomParser::m_flags
extern "C" Q_DECL_EXPORT
int ritual_get_16QQmlCustomParser7m_flags(QQmlCustomParser *self) {
  return static_cast<int>(self->m_flags.toInt());
}

//  writes the data member Flags QQmlCustomParser::m_flags
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlCustomParser7m_flags(
    QQmlCustomParser *self,
    int value) {
  self->m_flags = QFlags<QQmlCustomParser::Flag>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QQmlCustomParser::QQmlCustomParser()
extern "C" Q_DECL_EXPORT
QQmlCustomParser *ritual_ZN16QQmlCustomParserC1Ev() {
  return new CuteQQmlCustomParser();
}

//  QQmlCustomParser::QQmlCustomParser(Flags f)
extern "C" Q_DECL_EXPORT
QQmlCustomParser *ritual_ZN16QQmlCustomParserC1E6QFlagsINS_4FlagEE(int f) {
  return new CuteQQmlCustomParser(
      QFlags<QQmlCustomParser::Flag>::fromInt(f));
}

//  a Python function taken by a CuteQQmlCustomParser, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlCustomParser(
    QQmlCustomParser *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlCustomParser *>(self)->take(key, call);
}

//  the QMetaType of QQmlCustomParser, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlCustomParser() {
  return new QMetaType(QMetaType::fromType<QQmlCustomParser>());
}

//  the QMetaType of QHash<int, QQmlCustomParser *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_int_QQmlCustomParser_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<int, QQmlCustomParser *>>());
}

//  the QMetaAssociation of QHash<int, QQmlCustomParser *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_int_QQmlCustomParser_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<int, QQmlCustomParser *>>());
}
