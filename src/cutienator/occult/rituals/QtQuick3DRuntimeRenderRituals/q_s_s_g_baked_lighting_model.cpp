//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGBakedLightingModel::QSSGBakedLightingModel(const QSSGRenderModel
//      *model, const QVector<QSSGRenderableObjectHandle> &renderables)
extern "C" Q_DECL_EXPORT
QSSGBakedLightingModel *ritual_ZN22QSSGBakedLightingModelC1EPK15QSSGRenderModelRK5QListI26QSSGRenderableObjectHandleE(
    const QSSGRenderModel *model,
    const QVector<QSSGRenderableObjectHandle> *renderables) {
  return new QSSGBakedLightingModel(model, *renderables);
}

//  QSSGBakedLightingModel::~QSSGBakedLightingModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGBakedLightingModelD1Ev(QSSGBakedLightingModel *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>
#include <QtCore/qlist.h>

//  QSSGBakedLightingModel::QSSGBakedLightingModel(const
//      QSSGBakedLightingModel &other)
extern "C" Q_DECL_EXPORT
QSSGBakedLightingModel *ritual_ZN22QSSGBakedLightingModelC1ERKS_(
    const QSSGBakedLightingModel *other) {
  return new QSSGBakedLightingModel(*other);
}

//  reads the data member const QSSGRenderModel *
//      QSSGBakedLightingModel::model
extern "C" Q_DECL_EXPORT
const QSSGRenderModel *ritual_get_22QSSGBakedLightingModel5model(
    QSSGBakedLightingModel *self) {
  return self->model;
}

//  writes the data member const QSSGRenderModel *
//      QSSGBakedLightingModel::model
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGBakedLightingModel5model(
    QSSGBakedLightingModel *self,
    const QSSGRenderModel *value) {
  self->model = value;
}

//  reads the data member QVector<QSSGRenderableObjectHandle>
//      QSSGBakedLightingModel::renderables
extern "C" Q_DECL_EXPORT
QList<QSSGRenderableObjectHandle> *ritual_get_22QSSGBakedLightingModel11renderables(
    QSSGBakedLightingModel *self) {
  return &self->renderables;
}

//  writes the data member QVector<QSSGRenderableObjectHandle>
//      QSSGBakedLightingModel::renderables
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGBakedLightingModel11renderables(
    QSSGBakedLightingModel *self,
    const QList<QSSGRenderableObjectHandle> *value) {
  self->renderables = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QSSGBakedLightingModel>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGBakedLightingModel> *ritual_list_make_QSSGBakedLightingModel() {
  return new QList<QSSGBakedLightingModel>();
}

//  void QList<QSSGBakedLightingModel>::append(const QSSGBakedLightingModel
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGBakedLightingModel(
    QList<QSSGBakedLightingModel> *self,
    const QSSGBakedLightingModel *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGBakedLightingModel>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGBakedLightingModel(
    const QList<QSSGBakedLightingModel> *self) {
  return self->size();
}

//  const QSSGBakedLightingModel &QList<QSSGBakedLightingModel>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QSSGBakedLightingModel *ritual_list_at_QSSGBakedLightingModel(
    const QList<QSSGBakedLightingModel> *self,
    long long index) {
  return new QSSGBakedLightingModel(self->at(index));
}

//  QList<QSSGBakedLightingModel>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGBakedLightingModel(
    QList<QSSGBakedLightingModel> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGBakedLightingModel, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGBakedLightingModel() {
  return new QMetaType(QMetaType::fromType<QSSGBakedLightingModel>());
}

//  the QMetaType of QList<QSSGBakedLightingModel>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGBakedLightingModel() {
  return new QMetaType(QMetaType::fromType<QList<QSSGBakedLightingModel>>());
}

//  the QMetaSequence of QList<QSSGBakedLightingModel>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGBakedLightingModel() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGBakedLightingModel>>());
}
