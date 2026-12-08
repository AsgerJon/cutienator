//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmllocale_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtQml/private/qtqmlglobal_p.h>
#if QT_CONFIG(qml_locale)
#if QT_CONFIG(qml_locale)
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmllocale_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  void QQmlLocale::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQmlLocale22qt_qmlMarker_anonymousEv(QQmlLocale *self) {
  self->qt_qmlMarker_anonymous();
}

//  QV4::ReturnedValue QQmlLocale::locale(QV4::ExecutionEngine *engine, const
//      QString &localeName)
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN10QQmlLocale6localeEPN3QV415ExecutionEngineERK7QString(
    QV4::ExecutionEngine *engine,
    const QString *localeName) {
  return QQmlLocale::locale(engine, *localeName);
}

//  void QQmlLocale::registerStringLocaleCompare(QV4::ExecutionEngine
//      *engine)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQmlLocale27registerStringLocaleCompareEPN3QV415ExecutionEngineE(
    QV4::ExecutionEngine *engine) {
  QQmlLocale::registerStringLocaleCompare(engine);
}

//  QV4::ReturnedValue QQmlLocale::method_localeCompare(const
//      QV4::FunctionObject *a0, const QV4::Value *thisObject, const
//      QV4::Value *argv, int argc)
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZN10QQmlLocale20method_localeCompareEPKN3QV414FunctionObjectEPKNS0_5ValueES6_i(
    const QV4::FunctionObject *a0,
    const QV4::Value *thisObject,
    const QV4::Value *argv,
    int argc) {
  return QQmlLocale::method_localeCompare(a0, thisObject, argv, argc);
}

//  QQmlLocale::~QQmlLocale()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQmlLocaleD1Ev(QQmlLocale *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_locale)
#endif  // QT_CONFIG(qml_locale)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_locale)
#if QT_CONFIG(qml_locale)
#include <QtCore/qlist.h>

//  QQmlLocale::QQmlLocale()
extern "C" Q_DECL_EXPORT
QQmlLocale *ritual_ZN10QQmlLocaleC1Ev() {
  return new QQmlLocale();
}

//  QQmlLocale::QQmlLocale(const QQmlLocale &other)
extern "C" Q_DECL_EXPORT
QQmlLocale *ritual_ZN10QQmlLocaleC1ERKS_(const QQmlLocale *other) {
  return new QQmlLocale(*other);
}

//  QList<QQmlLocale::DayOfWeek>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlLocale::DayOfWeek> *ritual_list_make_QQmlLocale__DayOfWeek() {
  return new QList<QQmlLocale::DayOfWeek>();
}

//  void QList<QQmlLocale::DayOfWeek>::append(const QQmlLocale::DayOfWeek
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlLocale__DayOfWeek(
    QList<QQmlLocale::DayOfWeek> *self,
    QQmlLocale::DayOfWeek element) {
  self->append(element);
}

//  qsizetype QList<QQmlLocale::DayOfWeek>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlLocale__DayOfWeek(
    const QList<QQmlLocale::DayOfWeek> *self) {
  return self->size();
}

//  const QQmlLocale::DayOfWeek &QList<QQmlLocale::DayOfWeek>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QQmlLocale::DayOfWeek ritual_list_at_QQmlLocale__DayOfWeek(
    const QList<QQmlLocale::DayOfWeek> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQmlLocale::DayOfWeek>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlLocale__DayOfWeek(
    QList<QQmlLocale::DayOfWeek> *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_locale)
#endif  // QT_CONFIG(qml_locale)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_locale)
#if QT_CONFIG(qml_locale)

//  the QMetaType of QQmlLocale, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlLocale() {
  return new QMetaType(QMetaType::fromType<QQmlLocale>());
}

//  the meta-object moc wrote for QQmlLocale, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlLocale() {
  return &QQmlLocale::staticMetaObject;
}

//  the QMetaType of QList<QQmlLocale::DayOfWeek>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlLocale__DayOfWeek() {
  return new QMetaType(QMetaType::fromType<QList<QQmlLocale::DayOfWeek>>());
}

//  the QMetaSequence of QList<QQmlLocale::DayOfWeek>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlLocale__DayOfWeek() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlLocale::DayOfWeek>>());
}

#endif  // QT_CONFIG(qml_locale)
#endif  // QT_CONFIG(qml_locale)
