//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/bars3dcontroller_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/bars3dcontroller_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Bars3DController::ChangeRow::~ChangeRow()
extern "C" Q_DECL_EXPORT
void ritual_ZN16Bars3DController9ChangeRowD1Ev(
    Bars3DController::ChangeRow *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  Bars3DController::ChangeRow::ChangeRow()
extern "C" Q_DECL_EXPORT
Bars3DController::ChangeRow *ritual_ZN16Bars3DController9ChangeRowC1Ev() {
  return new Bars3DController::ChangeRow();
}

//  Bars3DController::ChangeRow::ChangeRow(const Bars3DController::ChangeRow
//      &other)
extern "C" Q_DECL_EXPORT
Bars3DController::ChangeRow *ritual_ZN16Bars3DController9ChangeRowC1ERKS0_(
    const Bars3DController::ChangeRow *other) {
  return new Bars3DController::ChangeRow(*other);
}

//  reads the data member QBar3DSeries * Bars3DController::ChangeRow::series
extern "C" Q_DECL_EXPORT
QBar3DSeries *ritual_get_16Bars3DController9ChangeRow6series(
    Bars3DController::ChangeRow *self) {
  return self->series;
}

//  writes the data member QBar3DSeries * Bars3DController::ChangeRow::series
extern "C" Q_DECL_EXPORT
void ritual_set_16Bars3DController9ChangeRow6series(
    Bars3DController::ChangeRow *self,
    QBar3DSeries *value) {
  self->series = value;
}

//  reads the data member int Bars3DController::ChangeRow::row
extern "C" Q_DECL_EXPORT
int ritual_get_16Bars3DController9ChangeRow3row(
    Bars3DController::ChangeRow *self) {
  return self->row;
}

//  writes the data member int Bars3DController::ChangeRow::row
extern "C" Q_DECL_EXPORT
void ritual_set_16Bars3DController9ChangeRow3row(
    Bars3DController::ChangeRow *self,
    int value) {
  self->row = value;
}

//  QList<Bars3DController::ChangeRow>::QList()
extern "C" Q_DECL_EXPORT
QList<Bars3DController::ChangeRow> *ritual_list_make_Bars3DController__ChangeRow() {
  return new QList<Bars3DController::ChangeRow>();
}

//  void QList<Bars3DController::ChangeRow>::append(const
//      Bars3DController::ChangeRow &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Bars3DController__ChangeRow(
    QList<Bars3DController::ChangeRow> *self,
    const Bars3DController::ChangeRow *element) {
  self->append(*element);
}

//  qsizetype QList<Bars3DController::ChangeRow>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Bars3DController__ChangeRow(
    const QList<Bars3DController::ChangeRow> *self) {
  return self->size();
}

//  const Bars3DController::ChangeRow
//      &QList<Bars3DController::ChangeRow>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Bars3DController::ChangeRow *ritual_list_at_Bars3DController__ChangeRow(
    const QList<Bars3DController::ChangeRow> *self,
    long long index) {
  return new Bars3DController::ChangeRow(self->at(index));
}

//  QList<Bars3DController::ChangeRow>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Bars3DController__ChangeRow(
    QList<Bars3DController::ChangeRow> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Bars3DController::ChangeRow, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Bars3DController_ChangeRow() {
  return new QMetaType(QMetaType::fromType<Bars3DController::ChangeRow>());
}

//  the QMetaType of QList<Bars3DController::ChangeRow>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Bars3DController__ChangeRow() {
  return new QMetaType(QMetaType::fromType<QList<Bars3DController::ChangeRow>>());
}

//  the QMetaSequence of QList<Bars3DController::ChangeRow>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Bars3DController__ChangeRow() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Bars3DController::ChangeRow>>());
}
