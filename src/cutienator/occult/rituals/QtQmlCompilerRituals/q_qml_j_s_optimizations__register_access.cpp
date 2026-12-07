//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsoptimizations_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsoptimizations_p.h>
#include <QtQmlCompiler/private/qqmljsregistercontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QQmlJSOptimizations::RegisterAccess::RegisterAccess()
extern "C" Q_DECL_EXPORT
QQmlJSOptimizations::RegisterAccess *ritual_ZN19QQmlJSOptimizations14RegisterAccessC1Ev() {
  return new QQmlJSOptimizations::RegisterAccess();
}

//  reads the data member QList<QQmlJSRegisterContent>
//      QQmlJSOptimizations::RegisterAccess::trackedTypes
extern "C" Q_DECL_EXPORT
QList<QQmlJSRegisterContent> *ritual_get_19QQmlJSOptimizations14RegisterAccess12trackedTypes(
    QQmlJSOptimizations::RegisterAccess *self) {
  return &self->trackedTypes;
}

//  writes the data member QList<QQmlJSRegisterContent>
//      QQmlJSOptimizations::RegisterAccess::trackedTypes
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSOptimizations14RegisterAccess12trackedTypes(
    QQmlJSOptimizations::RegisterAccess *self,
    const QList<QQmlJSRegisterContent> *value) {
  self->trackedTypes = *value;
}

//  reads the data member QHash<int, QQmlJSRegisterContent>
//      QQmlJSOptimizations::RegisterAccess::typeReaders
extern "C" Q_DECL_EXPORT
QHash<int, QQmlJSRegisterContent> *ritual_get_19QQmlJSOptimizations14RegisterAccess11typeReaders(
    QQmlJSOptimizations::RegisterAccess *self) {
  return &self->typeReaders;
}

//  writes the data member QHash<int, QQmlJSRegisterContent>
//      QQmlJSOptimizations::RegisterAccess::typeReaders
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSOptimizations14RegisterAccess11typeReaders(
    QQmlJSOptimizations::RegisterAccess *self,
    const QHash<int, QQmlJSRegisterContent> *value) {
  self->typeReaders = *value;
}

//  reads the data member int
//      QQmlJSOptimizations::RegisterAccess::trackedRegister
extern "C" Q_DECL_EXPORT
int ritual_get_19QQmlJSOptimizations14RegisterAccess15trackedRegister(
    QQmlJSOptimizations::RegisterAccess *self) {
  return self->trackedRegister;
}

//  writes the data member int
//      QQmlJSOptimizations::RegisterAccess::trackedRegister
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSOptimizations14RegisterAccess15trackedRegister(
    QQmlJSOptimizations::RegisterAccess *self,
    int value) {
  self->trackedRegister = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlJSOptimizations::RegisterAccess::~RegisterAccess()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlJSOptimizations14RegisterAccessD1Ev(
    QQmlJSOptimizations::RegisterAccess *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSOptimizations::RegisterAccess, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSOptimizations_RegisterAccess() {
  return new QMetaType(QMetaType::fromType<QQmlJSOptimizations::RegisterAccess>());
}
