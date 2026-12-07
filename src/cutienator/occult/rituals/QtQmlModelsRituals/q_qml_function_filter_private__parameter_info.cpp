//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlfunctionfilter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlfunctionfilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlFunctionFilterPrivate::ParameterInfo::~ParameterInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlFunctionFilterPrivate13ParameterInfoD1Ev(
    QQmlFunctionFilterPrivate::ParameterInfo *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtCore/qvariant.h>
#include <QtCore/qmetatype.h>

//  QQmlFunctionFilterPrivate::ParameterInfo::ParameterInfo()
extern "C" Q_DECL_EXPORT
QQmlFunctionFilterPrivate::ParameterInfo *ritual_ZN25QQmlFunctionFilterPrivate13ParameterInfoC1Ev() {
  return new QQmlFunctionFilterPrivate::ParameterInfo();
}

//  QQmlFunctionFilterPrivate::ParameterInfo::ParameterInfo(const
//      QQmlFunctionFilterPrivate::ParameterInfo &other)
extern "C" Q_DECL_EXPORT
QQmlFunctionFilterPrivate::ParameterInfo *ritual_ZN25QQmlFunctionFilterPrivate13ParameterInfoC1ERKS0_(
    const QQmlFunctionFilterPrivate::ParameterInfo *other) {
  return new QQmlFunctionFilterPrivate::ParameterInfo(*other);
}

//  reads the data member int
//      QQmlFunctionFilterPrivate::ParameterInfo::roleId
extern "C" Q_DECL_EXPORT
int ritual_get_25QQmlFunctionFilterPrivate13ParameterInfo6roleId(
    QQmlFunctionFilterPrivate::ParameterInfo *self) {
  return self->roleId;
}

//  writes the data member int
//      QQmlFunctionFilterPrivate::ParameterInfo::roleId
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlFunctionFilterPrivate13ParameterInfo6roleId(
    QQmlFunctionFilterPrivate::ParameterInfo *self,
    int value) {
  self->roleId = value;
}

//  reads the data member QVariant
//      QQmlFunctionFilterPrivate::ParameterInfo::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_25QQmlFunctionFilterPrivate13ParameterInfo5value(
    QQmlFunctionFilterPrivate::ParameterInfo *self) {
  return &self->value;
}

//  writes the data member QVariant
//      QQmlFunctionFilterPrivate::ParameterInfo::value
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlFunctionFilterPrivate13ParameterInfo5value(
    QQmlFunctionFilterPrivate::ParameterInfo *self,
    const QVariant *value) {
  self->value = *value;
}

//  reads the data member QMetaType
//      QQmlFunctionFilterPrivate::ParameterInfo::expectedType
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_25QQmlFunctionFilterPrivate13ParameterInfo12expectedType(
    QQmlFunctionFilterPrivate::ParameterInfo *self) {
  return &self->expectedType;
}

//  writes the data member QMetaType
//      QQmlFunctionFilterPrivate::ParameterInfo::expectedType
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlFunctionFilterPrivate13ParameterInfo12expectedType(
    QQmlFunctionFilterPrivate::ParameterInfo *self,
    const QMetaType *value) {
  self->expectedType = *value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  QList<QQmlFunctionFilterPrivate::ParameterInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlFunctionFilterPrivate::ParameterInfo> *ritual_list_make_QQmlFunctionFilterPrivate__ParameterInfo() {
  return new QList<QQmlFunctionFilterPrivate::ParameterInfo>();
}

//  void QList<QQmlFunctionFilterPrivate::ParameterInfo>::append(const
//      QQmlFunctionFilterPrivate::ParameterInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlFunctionFilterPrivate__ParameterInfo(
    QList<QQmlFunctionFilterPrivate::ParameterInfo> *self,
    const QQmlFunctionFilterPrivate::ParameterInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlFunctionFilterPrivate::ParameterInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlFunctionFilterPrivate__ParameterInfo(
    const QList<QQmlFunctionFilterPrivate::ParameterInfo> *self) {
  return self->size();
}

//  const QQmlFunctionFilterPrivate::ParameterInfo
//      &QList<QQmlFunctionFilterPrivate::ParameterInfo>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQmlFunctionFilterPrivate::ParameterInfo *ritual_list_at_QQmlFunctionFilterPrivate__ParameterInfo(
    const QList<QQmlFunctionFilterPrivate::ParameterInfo> *self,
    long long index) {
  return new QQmlFunctionFilterPrivate::ParameterInfo(self->at(index));
}

//  QList<QQmlFunctionFilterPrivate::ParameterInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlFunctionFilterPrivate__ParameterInfo(
    QList<QQmlFunctionFilterPrivate::ParameterInfo> *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  the QMetaType of QQmlFunctionFilterPrivate::ParameterInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlFunctionFilterPrivate_ParameterInfo() {
  return new QMetaType(QMetaType::fromType<QQmlFunctionFilterPrivate::ParameterInfo>());
}

//  the QMetaType of QList<QQmlFunctionFilterPrivate::ParameterInfo>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlFunctionFilterPrivate__ParameterInfo() {
  return new QMetaType(QMetaType::fromType<QList<QQmlFunctionFilterPrivate::ParameterInfo>>());
}

//  the QMetaSequence of QList<QQmlFunctionFilterPrivate::ParameterInfo>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlFunctionFilterPrivate__ParameterInfo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlFunctionFilterPrivate::ParameterInfo>>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
