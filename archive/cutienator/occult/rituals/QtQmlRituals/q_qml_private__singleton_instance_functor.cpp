//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
#include <QtQml/QtQml>
#include <QtQml/qqmlprivate.h>

//  QObject *QQmlPrivate::SingletonInstanceFunctor::operator()(QQmlEngine
//      *a0, QJSEngine *a1)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN11QQmlPrivate24SingletonInstanceFunctorclEP10QQmlEngineP9QJSEngine(
    QQmlPrivate::SingletonInstanceFunctor *self,
    QQmlEngine *a0,
    QJSEngine *a1) {
  return self->operator()(a0, a1);
}

//  QQmlPrivate::SingletonInstanceFunctor::~SingletonInstanceFunctor()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlPrivate24SingletonInstanceFunctorD1Ev(
    QQmlPrivate::SingletonInstanceFunctor *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlPrivate::SingletonInstanceFunctor::SingletonInstanceFunctor()
extern "C" Q_DECL_EXPORT
QQmlPrivate::SingletonInstanceFunctor *ritual_ZN11QQmlPrivate24SingletonInstanceFunctorC1Ev() {
  return new QQmlPrivate::SingletonInstanceFunctor();
}

//  QQmlPrivate::SingletonInstanceFunctor::SingletonInstanceFunctor(const
//      QQmlPrivate::SingletonInstanceFunctor &other)
extern "C" Q_DECL_EXPORT
QQmlPrivate::SingletonInstanceFunctor *ritual_ZN11QQmlPrivate24SingletonInstanceFunctorC1ERKS0_(
    const QQmlPrivate::SingletonInstanceFunctor *other) {
  return new QQmlPrivate::SingletonInstanceFunctor(*other);
}

//  reads the data member QQmlEngine *
//      QQmlPrivate::SingletonInstanceFunctor::m_engine
extern "C" Q_DECL_EXPORT
QQmlEngine *ritual_get_11QQmlPrivate24SingletonInstanceFunctor8m_engine(
    QQmlPrivate::SingletonInstanceFunctor *self) {
  return self->m_engine;
}

//  writes the data member QQmlEngine *
//      QQmlPrivate::SingletonInstanceFunctor::m_engine
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24SingletonInstanceFunctor8m_engine(
    QQmlPrivate::SingletonInstanceFunctor *self,
    QQmlEngine *value) {
  self->m_engine = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qobject.h>

//  reads the data member QPointer<QObject>
//      QQmlPrivate::SingletonInstanceFunctor::m_object
extern "C" Q_DECL_EXPORT
QObject *ritual_get_11QQmlPrivate24SingletonInstanceFunctor8m_object(
    QQmlPrivate::SingletonInstanceFunctor *self) {
  return (self->m_object).data();
}

//  writes the data member QPointer<QObject>
//      QQmlPrivate::SingletonInstanceFunctor::m_object
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlPrivate24SingletonInstanceFunctor8m_object(
    QQmlPrivate::SingletonInstanceFunctor *self,
    QObject *value) {
  self->m_object = QPointer<QObject>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlPrivate::SingletonInstanceFunctor, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPrivate_SingletonInstanceFunctor() {
  return new QMetaType(QMetaType::fromType<QQmlPrivate::SingletonInstanceFunctor>());
}
