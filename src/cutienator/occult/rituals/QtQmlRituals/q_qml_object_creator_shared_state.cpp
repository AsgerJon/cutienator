//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlobjectcreator_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlobjectcreator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/private/qqmlfinalizer_p.h>
#include <QtQml/private/qqmlprofiler_p.h>
#include <QtQml/private/qrecursionwatcher_p.h>
#include <QtCore/qlist.h>

//  QQmlObjectCreatorSharedState::QQmlObjectCreatorSharedState()
extern "C" Q_DECL_EXPORT
QQmlObjectCreatorSharedState *ritual_ZN28QQmlObjectCreatorSharedStateC1Ev() {
  return new QQmlObjectCreatorSharedState();
}

//  reads the data member ObjectInCreationGCAnchorList
//      QQmlObjectCreatorSharedState::allJavaScriptObjects
extern "C" Q_DECL_EXPORT
ObjectInCreationGCAnchorList *ritual_get_28QQmlObjectCreatorSharedState20allJavaScriptObjects(
    QQmlObjectCreatorSharedState *self) {
  return &self->allJavaScriptObjects;
}

//  writes the data member ObjectInCreationGCAnchorList
//      QQmlObjectCreatorSharedState::allJavaScriptObjects
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlObjectCreatorSharedState20allJavaScriptObjects(
    QQmlObjectCreatorSharedState *self,
    const ObjectInCreationGCAnchorList *value) {
  self->allJavaScriptObjects = *value;
}

//  reads the data member QQmlComponentAttached *
//      QQmlObjectCreatorSharedState::componentAttached
extern "C" Q_DECL_EXPORT
QQmlComponentAttached *ritual_get_28QQmlObjectCreatorSharedState17componentAttached(
    QQmlObjectCreatorSharedState *self) {
  return self->componentAttached;
}

//  writes the data member QQmlComponentAttached *
//      QQmlObjectCreatorSharedState::componentAttached
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlObjectCreatorSharedState17componentAttached(
    QQmlObjectCreatorSharedState *self,
    QQmlComponentAttached *value) {
  self->componentAttached = value;
}

//  reads the data member QList<QQmlFinalizerHook *>
//      QQmlObjectCreatorSharedState::finalizeHooks
extern "C" Q_DECL_EXPORT
QList<QQmlFinalizerHook *> *ritual_get_28QQmlObjectCreatorSharedState13finalizeHooks(
    QQmlObjectCreatorSharedState *self) {
  return &self->finalizeHooks;
}

//  writes the data member QList<QQmlFinalizerHook *>
//      QQmlObjectCreatorSharedState::finalizeHooks
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlObjectCreatorSharedState13finalizeHooks(
    QQmlObjectCreatorSharedState *self,
    const QList<QQmlFinalizerHook *> *value) {
  self->finalizeHooks = *value;
}

//  reads the data member QQmlVmeProfiler
//      QQmlObjectCreatorSharedState::profiler
extern "C" Q_DECL_EXPORT
QQmlVmeProfiler *ritual_get_28QQmlObjectCreatorSharedState8profiler(
    QQmlObjectCreatorSharedState *self) {
  return &self->profiler;
}

//  writes the data member QQmlVmeProfiler
//      QQmlObjectCreatorSharedState::profiler
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlObjectCreatorSharedState8profiler(
    QQmlObjectCreatorSharedState *self,
    const QQmlVmeProfiler *value) {
  self->profiler = *value;
}

//  reads the data member QRecursionNode
//      QQmlObjectCreatorSharedState::recursionNode
extern "C" Q_DECL_EXPORT
QRecursionNode *ritual_get_28QQmlObjectCreatorSharedState13recursionNode(
    QQmlObjectCreatorSharedState *self) {
  return &self->recursionNode;
}

//  writes the data member QRecursionNode
//      QQmlObjectCreatorSharedState::recursionNode
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlObjectCreatorSharedState13recursionNode(
    QQmlObjectCreatorSharedState *self,
    const QRecursionNode *value) {
  self->recursionNode = *value;
}

//  reads the data member RequiredProperties
//      QQmlObjectCreatorSharedState::requiredProperties
extern "C" Q_DECL_EXPORT
RequiredProperties *ritual_get_28QQmlObjectCreatorSharedState18requiredProperties(
    QQmlObjectCreatorSharedState *self) {
  return &self->requiredProperties;
}

//  writes the data member RequiredProperties
//      QQmlObjectCreatorSharedState::requiredProperties
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlObjectCreatorSharedState18requiredProperties(
    QQmlObjectCreatorSharedState *self,
    const RequiredProperties *value) {
  self->requiredProperties = *value;
}

//  reads the data member QList<DeferredQPropertyBinding>
//      QQmlObjectCreatorSharedState::allQPropertyBindings
extern "C" Q_DECL_EXPORT
QList<DeferredQPropertyBinding> *ritual_get_28QQmlObjectCreatorSharedState20allQPropertyBindings(
    QQmlObjectCreatorSharedState *self) {
  return &self->allQPropertyBindings;
}

//  writes the data member QList<DeferredQPropertyBinding>
//      QQmlObjectCreatorSharedState::allQPropertyBindings
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlObjectCreatorSharedState20allQPropertyBindings(
    QQmlObjectCreatorSharedState *self,
    const QList<DeferredQPropertyBinding> *value) {
  self->allQPropertyBindings = *value;
}

//  reads the data member bool
//      QQmlObjectCreatorSharedState::hadTopLevelRequiredProperties
extern "C" Q_DECL_EXPORT
bool ritual_get_28QQmlObjectCreatorSharedState29hadTopLevelRequiredProperties(
    QQmlObjectCreatorSharedState *self) {
  return self->hadTopLevelRequiredProperties;
}

//  writes the data member bool
//      QQmlObjectCreatorSharedState::hadTopLevelRequiredProperties
extern "C" Q_DECL_EXPORT
void ritual_set_28QQmlObjectCreatorSharedState29hadTopLevelRequiredProperties(
    QQmlObjectCreatorSharedState *self,
    bool value) {
  self->hadTopLevelRequiredProperties = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlObjectCreatorSharedState, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlObjectCreatorSharedState() {
  return new QMetaType(QMetaType::fromType<QQmlObjectCreatorSharedState>());
}
