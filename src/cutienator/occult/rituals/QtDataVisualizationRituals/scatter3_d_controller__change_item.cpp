//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/scatter3dcontroller_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/scatter3dcontroller_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Scatter3DController::ChangeItem::~ChangeItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN19Scatter3DController10ChangeItemD1Ev(
    Scatter3DController::ChangeItem *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  Scatter3DController::ChangeItem::ChangeItem()
extern "C" Q_DECL_EXPORT
Scatter3DController::ChangeItem *ritual_ZN19Scatter3DController10ChangeItemC1Ev() {
  return new Scatter3DController::ChangeItem();
}

//  Scatter3DController::ChangeItem::ChangeItem(const
//      Scatter3DController::ChangeItem &other)
extern "C" Q_DECL_EXPORT
Scatter3DController::ChangeItem *ritual_ZN19Scatter3DController10ChangeItemC1ERKS0_(
    const Scatter3DController::ChangeItem *other) {
  return new Scatter3DController::ChangeItem(*other);
}

//  reads the data member QScatter3DSeries *
//      Scatter3DController::ChangeItem::series
extern "C" Q_DECL_EXPORT
QScatter3DSeries *ritual_get_19Scatter3DController10ChangeItem6series(
    Scatter3DController::ChangeItem *self) {
  return self->series;
}

//  writes the data member QScatter3DSeries *
//      Scatter3DController::ChangeItem::series
extern "C" Q_DECL_EXPORT
void ritual_set_19Scatter3DController10ChangeItem6series(
    Scatter3DController::ChangeItem *self,
    QScatter3DSeries *value) {
  self->series = value;
}

//  reads the data member int Scatter3DController::ChangeItem::index
extern "C" Q_DECL_EXPORT
int ritual_get_19Scatter3DController10ChangeItem5index(
    Scatter3DController::ChangeItem *self) {
  return self->index;
}

//  writes the data member int Scatter3DController::ChangeItem::index
extern "C" Q_DECL_EXPORT
void ritual_set_19Scatter3DController10ChangeItem5index(
    Scatter3DController::ChangeItem *self,
    int value) {
  self->index = value;
}

//  QList<Scatter3DController::ChangeItem>::QList()
extern "C" Q_DECL_EXPORT
QList<Scatter3DController::ChangeItem> *ritual_list_make_Scatter3DController__ChangeItem() {
  return new QList<Scatter3DController::ChangeItem>();
}

//  void QList<Scatter3DController::ChangeItem>::append(const
//      Scatter3DController::ChangeItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Scatter3DController__ChangeItem(
    QList<Scatter3DController::ChangeItem> *self,
    const Scatter3DController::ChangeItem *element) {
  self->append(*element);
}

//  qsizetype QList<Scatter3DController::ChangeItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Scatter3DController__ChangeItem(
    const QList<Scatter3DController::ChangeItem> *self) {
  return self->size();
}

//  const Scatter3DController::ChangeItem
//      &QList<Scatter3DController::ChangeItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Scatter3DController::ChangeItem *ritual_list_at_Scatter3DController__ChangeItem(
    const QList<Scatter3DController::ChangeItem> *self,
    long long index) {
  return new Scatter3DController::ChangeItem(self->at(index));
}

//  QList<Scatter3DController::ChangeItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Scatter3DController__ChangeItem(
    QList<Scatter3DController::ChangeItem> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Scatter3DController::ChangeItem, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Scatter3DController_ChangeItem() {
  return new QMetaType(QMetaType::fromType<Scatter3DController::ChangeItem>());
}

//  the QMetaType of QList<Scatter3DController::ChangeItem>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Scatter3DController__ChangeItem() {
  return new QMetaType(QMetaType::fromType<QList<Scatter3DController::ChangeItem>>());
}

//  the QMetaSequence of QList<Scatter3DController::ChangeItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Scatter3DController__ChangeItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Scatter3DController::ChangeItem>>());
}
