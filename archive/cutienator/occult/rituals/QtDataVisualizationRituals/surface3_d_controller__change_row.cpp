//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/surface3dcontroller_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/surface3dcontroller_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Surface3DController::ChangeRow::~ChangeRow()
extern "C" Q_DECL_EXPORT
void ritual_ZN19Surface3DController9ChangeRowD1Ev(
    Surface3DController::ChangeRow *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  Surface3DController::ChangeRow::ChangeRow()
extern "C" Q_DECL_EXPORT
Surface3DController::ChangeRow *ritual_ZN19Surface3DController9ChangeRowC1Ev() {
  return new Surface3DController::ChangeRow();
}

//  Surface3DController::ChangeRow::ChangeRow(const
//      Surface3DController::ChangeRow &other)
extern "C" Q_DECL_EXPORT
Surface3DController::ChangeRow *ritual_ZN19Surface3DController9ChangeRowC1ERKS0_(
    const Surface3DController::ChangeRow *other) {
  return new Surface3DController::ChangeRow(*other);
}

//  reads the data member QSurface3DSeries *
//      Surface3DController::ChangeRow::series
extern "C" Q_DECL_EXPORT
QSurface3DSeries *ritual_get_19Surface3DController9ChangeRow6series(
    Surface3DController::ChangeRow *self) {
  return self->series;
}

//  writes the data member QSurface3DSeries *
//      Surface3DController::ChangeRow::series
extern "C" Q_DECL_EXPORT
void ritual_set_19Surface3DController9ChangeRow6series(
    Surface3DController::ChangeRow *self,
    QSurface3DSeries *value) {
  self->series = value;
}

//  reads the data member int Surface3DController::ChangeRow::row
extern "C" Q_DECL_EXPORT
int ritual_get_19Surface3DController9ChangeRow3row(
    Surface3DController::ChangeRow *self) {
  return self->row;
}

//  writes the data member int Surface3DController::ChangeRow::row
extern "C" Q_DECL_EXPORT
void ritual_set_19Surface3DController9ChangeRow3row(
    Surface3DController::ChangeRow *self,
    int value) {
  self->row = value;
}

//  QList<Surface3DController::ChangeRow>::QList()
extern "C" Q_DECL_EXPORT
QList<Surface3DController::ChangeRow> *ritual_list_make_Surface3DController__ChangeRow() {
  return new QList<Surface3DController::ChangeRow>();
}

//  void QList<Surface3DController::ChangeRow>::append(const
//      Surface3DController::ChangeRow &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Surface3DController__ChangeRow(
    QList<Surface3DController::ChangeRow> *self,
    const Surface3DController::ChangeRow *element) {
  self->append(*element);
}

//  qsizetype QList<Surface3DController::ChangeRow>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Surface3DController__ChangeRow(
    const QList<Surface3DController::ChangeRow> *self) {
  return self->size();
}

//  const Surface3DController::ChangeRow
//      &QList<Surface3DController::ChangeRow>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Surface3DController::ChangeRow *ritual_list_at_Surface3DController__ChangeRow(
    const QList<Surface3DController::ChangeRow> *self,
    long long index) {
  return new Surface3DController::ChangeRow(self->at(index));
}

//  QList<Surface3DController::ChangeRow>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Surface3DController__ChangeRow(
    QList<Surface3DController::ChangeRow> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Surface3DController::ChangeRow, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Surface3DController_ChangeRow() {
  return new QMetaType(QMetaType::fromType<Surface3DController::ChangeRow>());
}

//  the QMetaType of QList<Surface3DController::ChangeRow>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Surface3DController__ChangeRow() {
  return new QMetaType(QMetaType::fromType<QList<Surface3DController::ChangeRow>>());
}

//  the QMetaSequence of QList<Surface3DController::ChangeRow>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Surface3DController__ChangeRow() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Surface3DController::ChangeRow>>());
}
