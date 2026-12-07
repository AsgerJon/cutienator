//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlinvokableservice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlinvokableservice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/qscxmlexecutablecontent.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/private/qscxmlinvokableservice_p.h>
#include <QtScxml/private/qscxmlstatemachine_p.h>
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

//  from ../qtscxml/src/scxml/qscxmlinvokableservice.cpp, line 117, as _ZN29QScxmlInvokableServicePrivateC1EP18QScxmlStateMachine
inline QScxmlInvokableServicePrivate::QScxmlInvokableServicePrivate(QScxmlStateMachine *parentStateMachine)
    : parentStateMachine(parentStateMachine)
{
    static int metaType = qRegisterMetaType<QScxmlInvokableService *>();
    Q_UNUSED(metaType);
}

//  from ../qtscxml/src/scxml/qscxmlinvokableservice.cpp, line 199, as _ZNK29QScxmlInvokableServicePrivate11calculateIdEP18QScxmlStateMachineRKN23QScxmlExecutableContent10InvokeInfoEPb
inline QString QScxmlInvokableServicePrivate::calculateId(
        QScxmlStateMachine *parent, const QScxmlExecutableContent::InvokeInfo &invokeInfo,
        bool *ok) const
{
    Q_ASSERT(ok);
    *ok = true;
    auto stateMachine = parent->tableData();

    if (invokeInfo.id != QScxmlExecutableContent::NoString) {
        return stateMachine->string(invokeInfo.id);
    }

    const QString newId = QScxmlStateMachinePrivate::generateSessionId(
                stateMachine->string(invokeInfo.prefix));

    if (invokeInfo.location != QScxmlExecutableContent::NoString) {
        auto idloc = stateMachine->string(invokeInfo.location);
        auto ctxt = stateMachine->string(invokeInfo.context);
        *ok = parent->dataModel()->setScxmlProperty(idloc, newId, ctxt);
        if (!*ok)
            return QString();
    }

    return newId;
}

//  from ../qtscxml/src/scxml/qscxmlinvokableservice.cpp, line 225, as _ZNK29QScxmlInvokableServicePrivate13calculateDataEP18QScxmlStateMachineRK5QListIN23QScxmlExecutableContent13ParameterInfoEERKS2_IiEPb
inline QVariantMap QScxmlInvokableServicePrivate::calculateData(
        QScxmlStateMachine *parent,
        const QList<QScxmlExecutableContent::ParameterInfo> &parameters,
        const QList<QScxmlExecutableContent::StringId> &names,
        bool *ok) const
{
    Q_ASSERT(ok);

    QVariantMap result;
    auto dataModel = parent->dataModel();
    auto tableData = parent->tableData();

    for (const QScxmlExecutableContent::ParameterInfo &param : parameters) {
        auto name = tableData->string(param.name);

        if (param.expr != QScxmlExecutableContent::NoEvaluator) {
            *ok = false;
            auto v = dataModel->evaluateToVariant(param.expr, ok);
            if (!*ok)
                return QVariantMap();
            result.insert(name, v);
        } else {
            QString loc;
            if (param.location != QScxmlExecutableContent::NoString) {
                loc = tableData->string(param.location);
            }

            if (loc.isEmpty()) {
                // TODO: error message?
                *ok = false;
                return QVariantMap();
            }

            auto v = dataModel->scxmlProperty(loc);
            result.insert(name, v);
        }
    }

    for (QScxmlExecutableContent::StringId locid : names) {
        QString loc;
        if (locid != QScxmlExecutableContent::NoString) {
            loc = tableData->string(locid);
        }
        if (loc.isEmpty()) {
            // TODO: error message?
            *ok = false;
            return QVariantMap();
        }
        if (dataModel->hasScxmlProperty(loc)) {
            auto v = dataModel->scxmlProperty(loc);
            result.insert(loc, v);
        } else {
            *ok = false;
            return QVariantMap();
        }
    }

    return result;
}
//  -----------------------------------------------------------------------

//  A QScxmlInvokableServicePrivate that Python can take functions over in. Every QScxmlInvokableServicePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQScxmlInvokableServicePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQScxmlInvokableServicePrivate : public QScxmlInvokableServicePrivate {
public:
  using QScxmlInvokableServicePrivate::QScxmlInvokableServicePrivate;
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
      CuteQScxmlInvokableServicePrivateCall0 cuteCall = reinterpret_cast<CuteQScxmlInvokableServicePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QScxmlInvokableServicePrivate::QScxmlInvokableServicePrivate(QScxmlStateM
//      achine *parentStateMachine)
extern "C" Q_DECL_EXPORT
QScxmlInvokableServicePrivate *ritual_ZN29QScxmlInvokableServicePrivateC1EP18QScxmlStateMachine(
    QScxmlStateMachine *parentStateMachine) {
  return new CuteQScxmlInvokableServicePrivate(parentStateMachine);
}

//  QString QScxmlInvokableServicePrivate::calculateId(QScxmlStateMachine
//      *parent, const QScxmlExecutableContent::InvokeInfo &invokeInfo, bool
//      *ok) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK29QScxmlInvokableServicePrivate11calculateIdEP18QScxmlStateMachineRKN23QScxmlExecutableContent10InvokeInfoEPb(
    const QScxmlInvokableServicePrivate *self,
    QScxmlStateMachine *parent,
    const QScxmlExecutableContent::InvokeInfo *invokeInfo,
    bool *ok) {
  return new QString(self->calculateId(parent, *invokeInfo, ok));
}

//  QVariantMap
//      QScxmlInvokableServicePrivate::calculateData(QScxmlStateMachine
//      *parent, const QList<QScxmlExecutableContent::ParameterInfo>
//      &parameters, const QList<QScxmlExecutableContent::StringId> &names,
//      bool *ok) const
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_ZNK29QScxmlInvokableServicePrivate13calculateDataEP18QScxmlStateMachineRK5QListIN23QScxmlExecutableContent13ParameterInfoEERKS2_IiEPb(
    const QScxmlInvokableServicePrivate *self,
    QScxmlStateMachine *parent,
    const QList<QScxmlExecutableContent::ParameterInfo> *parameters,
    const QList<QScxmlExecutableContent::StringId> *names,
    bool *ok) {
  return new QMap<QString, QVariant>(
      self->calculateData(
          parent,
          *parameters,
          *names,
          ok));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QScxmlStateMachine *
//      QScxmlInvokableServicePrivate::parentStateMachine
extern "C" Q_DECL_EXPORT
QScxmlStateMachine *ritual_get_29QScxmlInvokableServicePrivate18parentStateMachine(
    QScxmlInvokableServicePrivate *self) {
  return self->parentStateMachine;
}

//  writes the data member QScxmlStateMachine *
//      QScxmlInvokableServicePrivate::parentStateMachine
extern "C" Q_DECL_EXPORT
void ritual_set_29QScxmlInvokableServicePrivate18parentStateMachine(
    QScxmlInvokableServicePrivate *self,
    QScxmlStateMachine *value) {
  self->parentStateMachine = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQScxmlInvokableServicePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QScxmlInvokableServicePrivate(
    QScxmlInvokableServicePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQScxmlInvokableServicePrivate *>(self)->take(key, call);
}

//  the QMetaType of QScxmlInvokableServicePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlInvokableServicePrivate() {
  return new QMetaType(QMetaType::fromType<QScxmlInvokableServicePrivate>());
}
