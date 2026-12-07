//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/qtqmlglobal.h>
#if QT_DEPRECATED_SINCE(6, 3)
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  QObject *QQmlPrivate::SingletonFunctor::operator()(QQmlEngine *a0,
//      QJSEngine *a1)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN11QQmlPrivate16SingletonFunctorclEP10QQmlEngineP9QJSEngine(
    QQmlPrivate::SingletonFunctor *self,
    QQmlEngine *a0,
    QJSEngine *a1) {
  return self->operator()(a0, a1);
}

//  QQmlPrivate::SingletonFunctor::~SingletonFunctor()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate16SingletonFunctorD1Ev(
    QQmlPrivate::SingletonFunctor *self) {
  delete self;
}

#endif  // QT_DEPRECATED_SINCE(6, 3)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_DEPRECATED_SINCE(6, 3)

//  QQmlPrivate::SingletonFunctor::SingletonFunctor()
extern "C" Q_DECL_EXPORT
QQmlPrivate::SingletonFunctor *ritual_ZN11QQmlPrivate16SingletonFunctorC1Ev() {
  return new QQmlPrivate::SingletonFunctor();
}

//  QQmlPrivate::SingletonFunctor::SingletonFunctor(const
//      QQmlPrivate::SingletonFunctor &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::SingletonFunctor *ritual_ZN11QQmlPrivate16SingletonFunctorC1ERKS0_(
    const QQmlPrivate::SingletonFunctor *other) {
  return new QQmlPrivate::SingletonFunctor(*other);
}

//  reads the data member bool QQmlPrivate::SingletonFunctor::alreadyCalled
extern "C" Q_DECL_EXPORT
bool ritual_get_11QQmlPrivate16SingletonFunctor13alreadyCalled(
    QQmlPrivate::SingletonFunctor *self) {
  return self->alreadyCalled;
}

//  writes the data member bool QQmlPrivate::SingletonFunctor::alreadyCalled
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate16SingletonFunctor13alreadyCalled(
    QQmlPrivate::SingletonFunctor *self,
    bool value) {
  self->alreadyCalled = value;
}

#endif  // QT_DEPRECATED_SINCE(6, 3)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qobject.h>

#if QT_DEPRECATED_SINCE(6, 3)

//  reads the data member QPointer<QObject>
//      QQmlPrivate::SingletonFunctor::m_object
extern "C" Q_DECL_EXPORT
QObject *ritual_get_11QQmlPrivate16SingletonFunctor8m_object(
    QQmlPrivate::SingletonFunctor *self) {
  return (self->m_object).data();
}

//  writes the data member QPointer<QObject>
//      QQmlPrivate::SingletonFunctor::m_object
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate16SingletonFunctor8m_object(
    QQmlPrivate::SingletonFunctor *self,
    QObject *value) {
  self->m_object = QPointer<QObject>(value);
}

#endif  // QT_DEPRECATED_SINCE(6, 3)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_DEPRECATED_SINCE(6, 3)

//  the QMetaType of QQmlPrivate::SingletonFunctor, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPrivate_SingletonFunctor() {
  return new QMetaType(QMetaType::fromType<QQmlPrivate::SingletonFunctor>());
}

#endif  // QT_DEPRECATED_SINCE(6, 3)
