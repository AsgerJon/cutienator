//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmladaptormodelenginedata_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_delegate_model)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmladaptormodelenginedata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmldmlistaccessordata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/qmlmodels/qqmldmlistaccessordata.cpp, line 27, as _ZN22QQmlDMListAccessorData12setModelDataERK8QVariant
inline void QQmlDMListAccessorData::setModelData(const QVariant &data) {
    if (data == cachedData)
        return;

    cachedData = data;
    cachedDataClean = false;
    static_cast<const VDMListDelegateDataType *>(QObjectPrivate::get(this)->metaObject)
            ->emitAllSignals(this);
}
//  -----------------------------------------------------------------------

//  void QQmlAdaptorModelEngineData::addProperty(QMetaObjectBuilder *builder,
//      int propertyId, const QByteArray &propertyName, const QByteArray
//      &propertyType, bool isWritable)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQmlAdaptorModelEngineData11addPropertyEP18QMetaObjectBuilderiRK10QByteArrayS4_b(
    QMetaObjectBuilder *builder,
    int propertyId,
    const QByteArray *propertyName,
    const QByteArray *propertyType,
    bool isWritable) {
  QQmlAdaptorModelEngineData::addProperty(
      builder,
      propertyId,
      *propertyName,
      *propertyType,
      isWritable);
}

//  QQmlAdaptorModelEngineData::~QQmlAdaptorModelEngineData()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQmlAdaptorModelEngineDataD1Ev(
    QQmlAdaptorModelEngineData *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_delegate_model)
#include <QtQml/QtQml>
#include <QtQml/private/qv4persistent_p.h>

//  QQmlAdaptorModelEngineData::QQmlAdaptorModelEngineData(const
//      QQmlAdaptorModelEngineData &other)
extern "C" Q_DECL_EXPORT
QQmlAdaptorModelEngineData *ritual_ZN26QQmlAdaptorModelEngineDataC1ERKS_(
    const QQmlAdaptorModelEngineData *other) {
  return new QQmlAdaptorModelEngineData(*other);
}

//  reads the data member QV4::ExecutionEngine *
//      QQmlAdaptorModelEngineData::v4
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine *ritual_get_26QQmlAdaptorModelEngineData2v4(
    QQmlAdaptorModelEngineData *self) {
  return self->v4;
}

//  writes the data member QV4::ExecutionEngine *
//      QQmlAdaptorModelEngineData::v4
extern "C" Q_DECL_EXPORT
void ritual_set_26QQmlAdaptorModelEngineData2v4(
    QQmlAdaptorModelEngineData *self,
    QV4::ExecutionEngine *value) {
  self->v4 = value;
}

//  reads the data member QV4::PersistentValue
//      QQmlAdaptorModelEngineData::listItemProto
extern "C" Q_DECL_EXPORT
QV4::PersistentValue *ritual_get_26QQmlAdaptorModelEngineData13listItemProto(
    QQmlAdaptorModelEngineData *self) {
  return &self->listItemProto;
}

//  writes the data member QV4::PersistentValue
//      QQmlAdaptorModelEngineData::listItemProto
extern "C" Q_DECL_EXPORT
void ritual_set_26QQmlAdaptorModelEngineData13listItemProto(
    QQmlAdaptorModelEngineData *self,
    const QV4::PersistentValue *value) {
  self->listItemProto = *value;
}

#endif  // QT_CONFIG(qml_delegate_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_delegate_model)

//  the QMetaType of QQmlAdaptorModelEngineData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlAdaptorModelEngineData() {
  return new QMetaType(QMetaType::fromType<QQmlAdaptorModelEngineData>());
}

#endif  // QT_CONFIG(qml_delegate_model)
