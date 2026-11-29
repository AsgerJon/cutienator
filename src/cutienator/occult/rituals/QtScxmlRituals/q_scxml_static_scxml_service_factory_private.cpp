//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlinvokableservice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/6.12.0/QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/6.12.0/QtScxml/private/qscxmlinvokableservice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/qscxmlexecutablecontent.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/private/qscxmlinvokableservice_p.h>
#include <QtScxml/private/qscxmlstatemachine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtscxml/src/scxml/qscxmlinvokableservice.cpp, line 124, as _ZN36QScxmlInvokableServiceFactoryPrivateC2ERKN23QScxmlExecutableContent10InvokeInfoERK5QListIiERKS4_INS0_13ParameterInfoEE
inline QScxmlInvokableServiceFactoryPrivate::QScxmlInvokableServiceFactoryPrivate(
        const QScxmlExecutableContent::InvokeInfo &invokeInfo,
        const QList<QScxmlExecutableContent::StringId> &namelist,
        const QList<QScxmlExecutableContent::ParameterInfo> &parameters)
    : invokeInfo(invokeInfo)
    , names(namelist)
    , parameters(parameters)
{}

//  from ../qtscxml/src/scxml/qscxmlinvokableservice.cpp, line 133, as _ZN38QScxmlStaticScxmlServiceFactoryPrivateC1EPK11QMetaObjectRKN23QScxmlExecutableContent10InvokeInfoERK5QListIiERKS7_INS3_13ParameterInfoEE
inline QScxmlStaticScxmlServiceFactoryPrivate::QScxmlStaticScxmlServiceFactoryPrivate(
        const QMetaObject *metaObject,
        const QScxmlExecutableContent::InvokeInfo &invokeInfo,
        const QList<QScxmlExecutableContent::StringId> &names,
        const QList<QScxmlExecutableContent::ParameterInfo> &parameters)
    : QScxmlInvokableServiceFactoryPrivate(invokeInfo, names, parameters), metaObject(metaObject)
{
}
//  -----------------------------------------------------------------------

//  QScxmlStaticScxmlServiceFactoryPrivate::QScxmlStaticScxmlServiceFactoryPr
//      ivate(const QMetaObject *metaObject, const
//      QScxmlExecutableContent::InvokeInfo &invokeInfo, const
//      QList<QScxmlExecutableContent::StringId> &names, const
//      QList<QScxmlExecutableContent::ParameterInfo> &parameters)
extern "C" Q_DECL_EXPORT
QScxmlStaticScxmlServiceFactoryPrivate *ritual_ZN38QScxmlStaticScxmlServiceFactoryPrivateC1EPK11QMetaObjectRKN23QScxmlExecutableContent10InvokeInfoERK5QListIiERKS7_INS3_13ParameterInfoEE(
    const QMetaObject *metaObject,
    const QScxmlExecutableContent::InvokeInfo *invokeInfo,
    const QList<QScxmlExecutableContent::StringId> *names,
    const QList<QScxmlExecutableContent::ParameterInfo> *parameters) {
  return new QScxmlStaticScxmlServiceFactoryPrivate(
      metaObject,
      *invokeInfo,
      *names,
      *parameters);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const QMetaObject *
//      QScxmlStaticScxmlServiceFactoryPrivate::metaObject
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_38QScxmlStaticScxmlServiceFactoryPrivate10metaObject(
    QScxmlStaticScxmlServiceFactoryPrivate *self) {
  return self->metaObject;
}

//  writes the data member const QMetaObject *
//      QScxmlStaticScxmlServiceFactoryPrivate::metaObject
extern "C" Q_DECL_EXPORT
void ritual_set_38QScxmlStaticScxmlServiceFactoryPrivate10metaObject(
    QScxmlStaticScxmlServiceFactoryPrivate *self,
    const QMetaObject *value) {
  self->metaObject = value;
}
