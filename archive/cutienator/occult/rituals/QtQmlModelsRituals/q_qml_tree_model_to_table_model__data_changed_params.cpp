//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmltreemodeltotablemodel_p_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_table_model)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmltreemodeltotablemodel_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlTreeModelToTableModel::DataChangedParams::DataChangedParams()
extern "C" Q_DECL_EXPORT
QQmlTreeModelToTableModel::DataChangedParams *ritual_ZN25QQmlTreeModelToTableModel17DataChangedParamsC1Ev() {
  return new QQmlTreeModelToTableModel::DataChangedParams();
}

//  reads the data member int
//      QQmlTreeModelToTableModel::DataChangedParams::top
extern "C" Q_DECL_EXPORT
int ritual_get_25QQmlTreeModelToTableModel17DataChangedParams3top(
    QQmlTreeModelToTableModel::DataChangedParams *self) {
  return self->top;
}

//  writes the data member int
//      QQmlTreeModelToTableModel::DataChangedParams::top
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlTreeModelToTableModel17DataChangedParams3top(
    QQmlTreeModelToTableModel::DataChangedParams *self,
    int value) {
  self->top = value;
}

//  reads the data member int
//      QQmlTreeModelToTableModel::DataChangedParams::bottom
extern "C" Q_DECL_EXPORT
int ritual_get_25QQmlTreeModelToTableModel17DataChangedParams6bottom(
    QQmlTreeModelToTableModel::DataChangedParams *self) {
  return self->bottom;
}

//  writes the data member int
//      QQmlTreeModelToTableModel::DataChangedParams::bottom
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlTreeModelToTableModel17DataChangedParams6bottom(
    QQmlTreeModelToTableModel::DataChangedParams *self,
    int value) {
  self->bottom = value;
}

#endif  // QT_CONFIG(qml_table_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_table_model)

//  QList<QQmlTreeModelToTableModel::DataChangedParams>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlTreeModelToTableModel::DataChangedParams> *ritual_list_make_QQmlTreeModelToTableModel__DataChangedParams() {
  return new QList<QQmlTreeModelToTableModel::DataChangedParams>();
}

//  void QList<QQmlTreeModelToTableModel::DataChangedParams>::append(const
//      QQmlTreeModelToTableModel::DataChangedParams &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlTreeModelToTableModel__DataChangedParams(
    QList<QQmlTreeModelToTableModel::DataChangedParams> *self,
    const QQmlTreeModelToTableModel::DataChangedParams *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlTreeModelToTableModel::DataChangedParams>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlTreeModelToTableModel__DataChangedParams(
    const QList<QQmlTreeModelToTableModel::DataChangedParams> *self) {
  return self->size();
}

//  const QQmlTreeModelToTableModel::DataChangedParams
//      &QList<QQmlTreeModelToTableModel::DataChangedParams>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQmlTreeModelToTableModel::DataChangedParams *ritual_list_at_QQmlTreeModelToTableModel__DataChangedParams(
    const QList<QQmlTreeModelToTableModel::DataChangedParams> *self,
    long long index) {
  return new QQmlTreeModelToTableModel::DataChangedParams(self->at(index));
}

//  QList<QQmlTreeModelToTableModel::DataChangedParams>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlTreeModelToTableModel__DataChangedParams(
    QList<QQmlTreeModelToTableModel::DataChangedParams> *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_table_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_table_model)

//  QQmlTreeModelToTableModel::DataChangedParams::~DataChangedParams()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQmlTreeModelToTableModel17DataChangedParamsD1Ev(
    QQmlTreeModelToTableModel::DataChangedParams *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_table_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_table_model)

//  the QMetaType of QQmlTreeModelToTableModel::DataChangedParams, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlTreeModelToTableModel_DataChangedParams() {
  return new QMetaType(QMetaType::fromType<QQmlTreeModelToTableModel::DataChangedParams>());
}

//  the QMetaType of QList<QQmlTreeModelToTableModel::DataChangedParams>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlTreeModelToTableModel__DataChangedParams() {
  return new QMetaType(QMetaType::fromType<QList<QQmlTreeModelToTableModel::DataChangedParams>>());
}

//  the QMetaSequence of QList<QQmlTreeModelToTableModel::DataChangedParams>,
//      as QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlTreeModelToTableModel__DataChangedParams() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlTreeModelToTableModel::DataChangedParams>>());
}

#endif  // QT_CONFIG(qml_table_model)
