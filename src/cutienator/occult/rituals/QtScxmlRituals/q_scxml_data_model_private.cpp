//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmldatamodel_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/qscxmldatamodel.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmldatamodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmldatamodel_p.h>
#include <QtScxml/qscxmlnulldatamodel.h>
#include <QtScxml/private/qscxmlstatemachine_p.h>
#include <QtCore/private/qfactoryloader_p.h>
#include <QtScxml/private/qscxmldatamodelplugin_p.h>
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

//  from ../qtscxml/src/scxml/qscxmldatamodel.cpp, line 149, as _ZN22QScxmlDataModelPrivate20instantiateDataModelEN13DocumentModel5Scxml13DataModelTypeE
inline QScxmlDataModel *QScxmlDataModelPrivate::instantiateDataModel(DocumentModel::Scxml::DataModelType type)
{
    QScxmlDataModel *dataModel = nullptr;
    switch (type) {
    case DocumentModel::Scxml::NullDataModel:
        dataModel = new QScxmlNullDataModel;
        break;
    case DocumentModel::Scxml::JSDataModel:
        dataModel = QScxmlDataModel::createScxmlDataModel(QStringLiteral("ecmascriptdatamodel"));
        break;
    case DocumentModel::Scxml::CppDataModel:
        break;
    default:
        Q_UNREACHABLE();
    }
    return dataModel;
}
//  -----------------------------------------------------------------------

//  A QScxmlDataModelPrivate that Python can take functions over in. Every QScxmlDataModelPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQScxmlDataModelPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQScxmlDataModelPrivate : public QScxmlDataModelPrivate {
public:
  using QScxmlDataModelPrivate::QScxmlDataModelPrivate;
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
      CuteQScxmlDataModelPrivateCall0 cuteCall = reinterpret_cast<CuteQScxmlDataModelPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QScxmlDataModel *QScxmlDataModelPrivate::q_func()
extern "C" Q_DECL_EXPORT
QScxmlDataModel *ritual_ZN22QScxmlDataModelPrivate6q_funcEv(
    QScxmlDataModelPrivate *self) {
  return self->q_func();
}

//  const QScxmlDataModel *QScxmlDataModelPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QScxmlDataModel *ritual_ZNK22QScxmlDataModelPrivate6q_funcEv(
    const QScxmlDataModelPrivate *self) {
  return self->q_func();
}

//  QScxmlDataModelPrivate::QScxmlDataModelPrivate()
extern "C" Q_DECL_EXPORT
QScxmlDataModelPrivate *ritual_ZN22QScxmlDataModelPrivateC1Ev() {
  return new CuteQScxmlDataModelPrivate();
}

//  QScxmlDataModel *QScxmlDataModelPrivate::instantiateDataModel(DocumentMod
//      el::Scxml::DataModelType type)
extern "C" Q_DECL_EXPORT
QScxmlDataModel *ritual_ZN22QScxmlDataModelPrivate20instantiateDataModelEN13DocumentModel5Scxml13DataModelTypeE(
    DocumentModel::Scxml::DataModelType type) {
  return QScxmlDataModelPrivate::instantiateDataModel(type);
}

//  void QScxmlDataModelPrivate::setStateMachine(QScxmlStateMachine
//      *stateMachine)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QScxmlDataModelPrivate15setStateMachineEP18QScxmlStateMachine(
    QScxmlDataModelPrivate *self,
    QScxmlStateMachine *stateMachine) {
  self->setStateMachine(stateMachine);
}

//  void QScxmlDataModelPrivate::emitStateMachineChanged(QScxmlStateMachine
//      *newValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QScxmlDataModelPrivate23emitStateMachineChangedEP18QScxmlStateMachine(
    QScxmlDataModelPrivate *self,
    QScxmlStateMachine *newValue) {
  self->emitStateMachineChanged(newValue);
}

//  size_t QScxmlDataModelPrivate::_qt_property_m_stateMachine_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN22QScxmlDataModelPrivate34_qt_property_m_stateMachine_offsetEv() {
  return QScxmlDataModelPrivate::_qt_property_m_stateMachine_offset();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQScxmlDataModelPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QScxmlDataModelPrivate(
    QScxmlDataModelPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQScxmlDataModelPrivate *>(self)->take(key, call);
}

//  the QMetaType of QScxmlDataModelPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlDataModelPrivate() {
  return new QMetaType(QMetaType::fromType<QScxmlDataModelPrivate>());
}
