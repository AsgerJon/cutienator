//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/surface3dcontroller_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/surface3dcontroller_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Surface3DController::ChangeItem::~ChangeItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN19Surface3DController10ChangeItemD1Ev(
    Surface3DController::ChangeItem *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qpoint.h>
#include <QtCore/qlist.h>

//  Surface3DController::ChangeItem::ChangeItem()
extern "C" Q_DECL_EXPORT
Surface3DController::ChangeItem *ritual_ZN19Surface3DController10ChangeItemC1Ev() {
  return new Surface3DController::ChangeItem();
}

//  Surface3DController::ChangeItem::ChangeItem(const
//      Surface3DController::ChangeItem &other)
extern "C" Q_DECL_EXPORT
Surface3DController::ChangeItem *ritual_ZN19Surface3DController10ChangeItemC1ERKS0_(
    const Surface3DController::ChangeItem *other) {
  return new Surface3DController::ChangeItem(*other);
}

//  reads the data member QSurface3DSeries *
//      Surface3DController::ChangeItem::series
extern "C" Q_DECL_EXPORT
QSurface3DSeries *ritual_get_19Surface3DController10ChangeItem6series(
    Surface3DController::ChangeItem *self) {
  return self->series;
}

//  writes the data member QSurface3DSeries *
//      Surface3DController::ChangeItem::series
extern "C" Q_DECL_EXPORT
void ritual_set_19Surface3DController10ChangeItem6series(
    Surface3DController::ChangeItem *self,
    QSurface3DSeries *value) {
  self->series = value;
}

//  reads the data member QPoint Surface3DController::ChangeItem::point
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_19Surface3DController10ChangeItem5point(
    Surface3DController::ChangeItem *self) {
  return &self->point;
}

//  writes the data member QPoint Surface3DController::ChangeItem::point
extern "C" Q_DECL_EXPORT
void ritual_set_19Surface3DController10ChangeItem5point(
    Surface3DController::ChangeItem *self,
    const QPoint *value) {
  self->point = *value;
}

//  QList<Surface3DController::ChangeItem>::QList()
extern "C" Q_DECL_EXPORT
QList<Surface3DController::ChangeItem> *ritual_list_make_Surface3DController__ChangeItem() {
  return new QList<Surface3DController::ChangeItem>();
}

//  void QList<Surface3DController::ChangeItem>::append(const
//      Surface3DController::ChangeItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Surface3DController__ChangeItem(
    QList<Surface3DController::ChangeItem> *self,
    const Surface3DController::ChangeItem *element) {
  self->append(*element);
}

//  qsizetype QList<Surface3DController::ChangeItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Surface3DController__ChangeItem(
    const QList<Surface3DController::ChangeItem> *self) {
  return self->size();
}

//  const Surface3DController::ChangeItem
//      &QList<Surface3DController::ChangeItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Surface3DController::ChangeItem *ritual_list_at_Surface3DController__ChangeItem(
    const QList<Surface3DController::ChangeItem> *self,
    long long index) {
  return new Surface3DController::ChangeItem(self->at(index));
}

//  QList<Surface3DController::ChangeItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Surface3DController__ChangeItem(
    QList<Surface3DController::ChangeItem> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Surface3DController::ChangeItem, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Surface3DController_ChangeItem() {
  return new QMetaType(QMetaType::fromType<Surface3DController::ChangeItem>());
}

//  the QMetaType of QList<Surface3DController::ChangeItem>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Surface3DController__ChangeItem() {
  return new QMetaType(QMetaType::fromType<QList<Surface3DController::ChangeItem>>());
}

//  the QMetaSequence of QList<Surface3DController::ChangeItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Surface3DController__ChangeItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Surface3DController::ChangeItem>>());
}
