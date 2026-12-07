//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmldelegatemodel_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmldelegatemodel_p.h>
#include <QtQmlModels/private/qqmldelegatemodel_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmldelegatemodel_p_p.h>
#include <QtQml/qqmlinfo.h>
#include <QtCore/private/qabstractitemmodel_p.h>
#include <QtCore/private/qcoreapplication_p.h>
#include <QtQml/private/qjsvalue_p.h>
#include <QtCore/private/qmetaobjectbuilder_p.h>
#include <QtQmlModels/private/qqmlabstractdelegatecomponent_p.h>
#include <QtQmlModels/private/qqmladaptormodel_p.h>
#include <QtQml/private/qqmlanybinding_p.h>
#include <QtQmlModels/private/qqmlchangeset_p.h>
#include <QtQml/private/qqmlcomponent_p.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtQml/private/qqmlpropertytopropertybinding_p.h>
#include <QtQmlModels/private/qqmltableinstancemodel_p.h>
#include <QtQmlModels/private/qquickpackage_p.h>
#include <QtQml/private/qv4functionobject_p.h>
#include <QtQml/private/qv4objectiterator_p.h>
#include <QtQml/private/qv4value_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qmlmodels/qqmldelegatemodel.cpp, line 2992, as local:qqmldelegatemodel.cpp:GroupEmitterListIt
typedef QQmlDelegateModelGroupEmitterList::iterator GroupEmitterListIt;

//  from ../qtdeclarative/src/qmlmodels/qqmldelegatemodel.cpp, line 2959, as _ZN29QQmlDelegateModelGroupPrivate8setModelEP17QQmlDelegateModelN18QQmlListCompositor5GroupE
inline void QQmlDelegateModelGroupPrivate::setModel(QQmlDelegateModel *m, Compositor::Group g)
{
    Q_ASSERT(!model);
    model = m;
    group = g;
}

//  from ../qtdeclarative/src/qmlmodels/qqmldelegatemodel.cpp, line 2966, as _ZN29QQmlDelegateModelGroupPrivate18isChangedConnectedEv
inline bool QQmlDelegateModelGroupPrivate::isChangedConnected()
{
    Q_Q(QQmlDelegateModelGroup);
    IS_SIGNAL_CONNECTED(q, QQmlDelegateModelGroup, changed, (const QJSValue &,const QJSValue &));
}

//  from ../qtdeclarative/src/qmlmodels/qqmldelegatemodel.cpp, line 2985, as _ZN29QQmlDelegateModelGroupPrivate16emitModelUpdatedEb
inline void QQmlDelegateModelGroupPrivate::emitModelUpdated(bool reset)
{
    for (QQmlDelegateModelGroupEmitterList::iterator it = emitters.begin(); it != emitters.end(); ++it)
        it->emitModelUpdated(changeSet, reset);
    changeSet.clear();
}

//  from ../qtdeclarative/src/qmlmodels/qqmldelegatemodel.cpp, line 2994, as _ZN29QQmlDelegateModelGroupPrivate14createdPackageEiP13QQuickPackage
inline void QQmlDelegateModelGroupPrivate::createdPackage(int index, QQuickPackage *package)
{
    for (GroupEmitterListIt it = emitters.begin(), end = emitters.end(); it != end; ++it)
        it->createdPackage(index, package);
}

//  from ../qtdeclarative/src/qmlmodels/qqmldelegatemodel.cpp, line 3000, as _ZN29QQmlDelegateModelGroupPrivate11initPackageEiP13QQuickPackage
inline void QQmlDelegateModelGroupPrivate::initPackage(int index, QQuickPackage *package)
{
    for (GroupEmitterListIt it = emitters.begin(), end = emitters.end(); it != end; ++it)
        it->initPackage(index, package);
}

//  from ../qtdeclarative/src/qmlmodels/qqmldelegatemodel.cpp, line 3006, as _ZN29QQmlDelegateModelGroupPrivate17destroyingPackageEP13QQuickPackage
inline void QQmlDelegateModelGroupPrivate::destroyingPackage(QQuickPackage *package)
{
    for (GroupEmitterListIt it = emitters.begin(), end = emitters.end(); it != end; ++it)
        it->destroyingPackage(package);
}
//  -----------------------------------------------------------------------

//  A QQmlDelegateModelGroupPrivate that Python can take functions over in. Every QQmlDelegateModelGroupPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQmlDelegateModelGroupPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQmlDelegateModelGroupPrivate : public QQmlDelegateModelGroupPrivate {
public:
  using QQmlDelegateModelGroupPrivate::QQmlDelegateModelGroupPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlDelegateModelGroupPrivateCall0 cuteCall = reinterpret_cast<CuteQQmlDelegateModelGroupPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQmlDelegateModelGroup *QQmlDelegateModelGroupPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlDelegateModelGroup *ritual_ZN29QQmlDelegateModelGroupPrivate6q_funcEv(
    QQmlDelegateModelGroupPrivate *self) {
  return self->q_func();
}

//  const QQmlDelegateModelGroup *QQmlDelegateModelGroupPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QQmlDelegateModelGroup *ritual_ZNK29QQmlDelegateModelGroupPrivate6q_funcEv(
    const QQmlDelegateModelGroupPrivate *self) {
  return self->q_func();
}

//  QQmlDelegateModelGroupPrivate::QQmlDelegateModelGroupPrivate()
extern "C" Q_DECL_EXPORT
QQmlDelegateModelGroupPrivate *ritual_ZN29QQmlDelegateModelGroupPrivateC1Ev() {
  return new CuteQQmlDelegateModelGroupPrivate();
}

//  QQmlDelegateModelGroupPrivate
//      *QQmlDelegateModelGroupPrivate::get(QQmlDelegateModelGroup *group)
extern "C" Q_DECL_EXPORT
QQmlDelegateModelGroupPrivate *ritual_ZN29QQmlDelegateModelGroupPrivate3getEP22QQmlDelegateModelGroup(
    QQmlDelegateModelGroup *group) {
  return QQmlDelegateModelGroupPrivate::get(group);
}

//  void QQmlDelegateModelGroupPrivate::setModel(QQmlDelegateModel *model,
//      Compositor::Group group)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQmlDelegateModelGroupPrivate8setModelEP17QQmlDelegateModelN18QQmlListCompositor5GroupE(
    QQmlDelegateModelGroupPrivate *self,
    QQmlDelegateModel *model,
    const Compositor::Group *group) {
  self->setModel(model, *group);
}

//  bool QQmlDelegateModelGroupPrivate::isChangedConnected()
extern "C" Q_DECL_EXPORT
bool ritual_ZN29QQmlDelegateModelGroupPrivate18isChangedConnectedEv(
    QQmlDelegateModelGroupPrivate *self) {
  return self->isChangedConnected();
}

//  void QQmlDelegateModelGroupPrivate::emitModelUpdated(bool reset)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQmlDelegateModelGroupPrivate16emitModelUpdatedEb(
    QQmlDelegateModelGroupPrivate *self,
    bool reset) {
  self->emitModelUpdated(reset);
}

//  void QQmlDelegateModelGroupPrivate::createdPackage(int index,
//      QQuickPackage *package)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQmlDelegateModelGroupPrivate14createdPackageEiP13QQuickPackage(
    QQmlDelegateModelGroupPrivate *self,
    int index,
    QQuickPackage *package) {
  self->createdPackage(index, package);
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)
#include <QtQmlModels/private/qqmlchangeset_p.h>
#include <QtCore/qstring.h>

//  reads the data member QQmlChangeSet
//      QQmlDelegateModelGroupPrivate::changeSet
extern "C" Q_DECL_EXPORT
QQmlChangeSet *ritual_get_29QQmlDelegateModelGroupPrivate9changeSet(
    QQmlDelegateModelGroupPrivate *self) {
  return &self->changeSet;
}

//  writes the data member QQmlChangeSet
//      QQmlDelegateModelGroupPrivate::changeSet
extern "C" Q_DECL_EXPORT
void ritual_set_29QQmlDelegateModelGroupPrivate9changeSet(
    QQmlDelegateModelGroupPrivate *self,
    const QQmlChangeSet *value) {
  self->changeSet = *value;
}

//  reads the data member QString QQmlDelegateModelGroupPrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_29QQmlDelegateModelGroupPrivate4name(
    QQmlDelegateModelGroupPrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QQmlDelegateModelGroupPrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_29QQmlDelegateModelGroupPrivate4name(
    QQmlDelegateModelGroupPrivate *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member bool QQmlDelegateModelGroupPrivate::defaultInclude
extern "C" Q_DECL_EXPORT
bool ritual_get_29QQmlDelegateModelGroupPrivate14defaultInclude(
    QQmlDelegateModelGroupPrivate *self) {
  return self->defaultInclude;
}

//  writes the data member bool QQmlDelegateModelGroupPrivate::defaultInclude
extern "C" Q_DECL_EXPORT
void ritual_set_29QQmlDelegateModelGroupPrivate14defaultInclude(
    QQmlDelegateModelGroupPrivate *self,
    bool value) {
  self->defaultInclude = value;
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  void QQmlDelegateModelGroupPrivate::initPackage(int index, QQuickPackage
//      *package)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQmlDelegateModelGroupPrivate11initPackageEiP13QQuickPackage(
    QQmlDelegateModelGroupPrivate *self,
    int index,
    QQuickPackage *package) {
  self->initPackage(index, package);
}

//  void QQmlDelegateModelGroupPrivate::destroyingPackage(QQuickPackage
//      *package)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QQmlDelegateModelGroupPrivate17destroyingPackageEP13QQuickPackage(
    QQmlDelegateModelGroupPrivate *self,
    QQuickPackage *package) {
  self->destroyingPackage(package);
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  reads the data member QPointer<QQmlDelegateModel>
//      QQmlDelegateModelGroupPrivate::model
extern "C" Q_DECL_EXPORT
QQmlDelegateModel *ritual_get_29QQmlDelegateModelGroupPrivate5model(
    QQmlDelegateModelGroupPrivate *self) {
  return (self->model).data();
}

//  writes the data member QPointer<QQmlDelegateModel>
//      QQmlDelegateModelGroupPrivate::model
extern "C" Q_DECL_EXPORT
void ritual_set_29QQmlDelegateModelGroupPrivate5model(
    QQmlDelegateModelGroupPrivate *self,
    QQmlDelegateModel *value) {
  self->model = QPointer<QQmlDelegateModel>(value);
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_delegate_model)
#if QT_CONFIG(qml_delegate_model)

//  a Python function taken by a CuteQQmlDelegateModelGroupPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlDelegateModelGroupPrivate(
    QQmlDelegateModelGroupPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlDelegateModelGroupPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQmlDelegateModelGroupPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlDelegateModelGroupPrivate() {
  return new QMetaType(QMetaType::fromType<QQmlDelegateModelGroupPrivate>());
}

#endif  // QT_CONFIG(qml_delegate_model)
#endif  // QT_CONFIG(qml_delegate_model)
