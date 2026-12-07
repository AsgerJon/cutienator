//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/bars3dcontroller_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/bars3dcontroller_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Bars3DController::ChangeItem::~ChangeItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN16Bars3DController10ChangeItemD1Ev(
    Bars3DController::ChangeItem *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qpoint.h>
#include <QtCore/qlist.h>

//  Bars3DController::ChangeItem::ChangeItem()
extern "C" Q_DECL_EXPORT
Bars3DController::ChangeItem *ritual_ZN16Bars3DController10ChangeItemC1Ev() {
  return new Bars3DController::ChangeItem();
}

//  Bars3DController::ChangeItem::ChangeItem(const
//      Bars3DController::ChangeItem &other)
extern "C" Q_DECL_EXPORT
Bars3DController::ChangeItem *ritual_ZN16Bars3DController10ChangeItemC1ERKS0_(
    const Bars3DController::ChangeItem *other) {
  return new Bars3DController::ChangeItem(*other);
}

//  reads the data member QBar3DSeries * Bars3DController::ChangeItem::series
extern "C" Q_DECL_EXPORT
QBar3DSeries *ritual_get_16Bars3DController10ChangeItem6series(
    Bars3DController::ChangeItem *self) {
  return self->series;
}

//  writes the data member QBar3DSeries *
//      Bars3DController::ChangeItem::series
extern "C" Q_DECL_EXPORT
void ritual_set_16Bars3DController10ChangeItem6series(
    Bars3DController::ChangeItem *self,
    QBar3DSeries *value) {
  self->series = value;
}

//  reads the data member QPoint Bars3DController::ChangeItem::point
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_16Bars3DController10ChangeItem5point(
    Bars3DController::ChangeItem *self) {
  return &self->point;
}

//  writes the data member QPoint Bars3DController::ChangeItem::point
extern "C" Q_DECL_EXPORT
void ritual_set_16Bars3DController10ChangeItem5point(
    Bars3DController::ChangeItem *self,
    const QPoint *value) {
  self->point = *value;
}

//  QList<Bars3DController::ChangeItem>::QList()
extern "C" Q_DECL_EXPORT
QList<Bars3DController::ChangeItem> *ritual_list_make_Bars3DController__ChangeItem() {
  return new QList<Bars3DController::ChangeItem>();
}

//  void QList<Bars3DController::ChangeItem>::append(const
//      Bars3DController::ChangeItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Bars3DController__ChangeItem(
    QList<Bars3DController::ChangeItem> *self,
    const Bars3DController::ChangeItem *element) {
  self->append(*element);
}

//  qsizetype QList<Bars3DController::ChangeItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Bars3DController__ChangeItem(
    const QList<Bars3DController::ChangeItem> *self) {
  return self->size();
}

//  const Bars3DController::ChangeItem
//      &QList<Bars3DController::ChangeItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Bars3DController::ChangeItem *ritual_list_at_Bars3DController__ChangeItem(
    const QList<Bars3DController::ChangeItem> *self,
    long long index) {
  return new Bars3DController::ChangeItem(self->at(index));
}

//  QList<Bars3DController::ChangeItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Bars3DController__ChangeItem(
    QList<Bars3DController::ChangeItem> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Bars3DController::ChangeItem, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Bars3DController_ChangeItem() {
  return new QMetaType(QMetaType::fromType<Bars3DController::ChangeItem>());
}

//  the QMetaType of QList<Bars3DController::ChangeItem>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Bars3DController__ChangeItem() {
  return new QMetaType(QMetaType::fromType<QList<Bars3DController::ChangeItem>>());
}

//  the QMetaSequence of QList<Bars3DController::ChangeItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Bars3DController__ChangeItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Bars3DController::ChangeItem>>());
}
