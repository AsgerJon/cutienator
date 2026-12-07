//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/scatter3dcontroller_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/scatter3dcontroller_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Scatter3DController::InsertRemoveRecord::InsertRemoveRecord()
extern "C" Q_DECL_EXPORT
Scatter3DController::InsertRemoveRecord *ritual_ZN19Scatter3DController18InsertRemoveRecordC1Ev() {
  return new Scatter3DController::InsertRemoveRecord();
}

//  Scatter3DController::InsertRemoveRecord::InsertRemoveRecord(bool
//      isInsert, int startIndex, int count, QAbstract3DSeries *series)
extern "C" Q_DECL_EXPORT
Scatter3DController::InsertRemoveRecord *ritual_ZN19Scatter3DController18InsertRemoveRecordC1EbiiP17QAbstract3DSeries(
    bool isInsert,
    int startIndex,
    int count,
    QAbstract3DSeries *series) {
  return new Scatter3DController::InsertRemoveRecord(
      isInsert,
      startIndex,
      count,
      series);
}

//  reads the data member bool
//      Scatter3DController::InsertRemoveRecord::m_isInsert
extern "C" Q_DECL_EXPORT
bool ritual_get_19Scatter3DController18InsertRemoveRecord10m_isInsert(
    Scatter3DController::InsertRemoveRecord *self) {
  return self->m_isInsert;
}

//  writes the data member bool
//      Scatter3DController::InsertRemoveRecord::m_isInsert
extern "C" Q_DECL_EXPORT
void ritual_set_19Scatter3DController18InsertRemoveRecord10m_isInsert(
    Scatter3DController::InsertRemoveRecord *self,
    bool value) {
  self->m_isInsert = value;
}

//  reads the data member int
//      Scatter3DController::InsertRemoveRecord::m_startIndex
extern "C" Q_DECL_EXPORT
int ritual_get_19Scatter3DController18InsertRemoveRecord12m_startIndex(
    Scatter3DController::InsertRemoveRecord *self) {
  return self->m_startIndex;
}

//  writes the data member int
//      Scatter3DController::InsertRemoveRecord::m_startIndex
extern "C" Q_DECL_EXPORT
void ritual_set_19Scatter3DController18InsertRemoveRecord12m_startIndex(
    Scatter3DController::InsertRemoveRecord *self,
    int value) {
  self->m_startIndex = value;
}

//  reads the data member int
//      Scatter3DController::InsertRemoveRecord::m_count
extern "C" Q_DECL_EXPORT
int ritual_get_19Scatter3DController18InsertRemoveRecord7m_count(
    Scatter3DController::InsertRemoveRecord *self) {
  return self->m_count;
}

//  writes the data member int
//      Scatter3DController::InsertRemoveRecord::m_count
extern "C" Q_DECL_EXPORT
void ritual_set_19Scatter3DController18InsertRemoveRecord7m_count(
    Scatter3DController::InsertRemoveRecord *self,
    int value) {
  self->m_count = value;
}

//  reads the data member QAbstract3DSeries *
//      Scatter3DController::InsertRemoveRecord::m_series
extern "C" Q_DECL_EXPORT
QAbstract3DSeries *ritual_get_19Scatter3DController18InsertRemoveRecord8m_series(
    Scatter3DController::InsertRemoveRecord *self) {
  return self->m_series;
}

//  writes the data member QAbstract3DSeries *
//      Scatter3DController::InsertRemoveRecord::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_19Scatter3DController18InsertRemoveRecord8m_series(
    Scatter3DController::InsertRemoveRecord *self,
    QAbstract3DSeries *value) {
  self->m_series = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<Scatter3DController::InsertRemoveRecord>::QList()
extern "C" Q_DECL_EXPORT
QList<Scatter3DController::InsertRemoveRecord> *ritual_list_make_Scatter3DController__InsertRemoveRecord() {
  return new QList<Scatter3DController::InsertRemoveRecord>();
}

//  void QList<Scatter3DController::InsertRemoveRecord>::append(const
//      Scatter3DController::InsertRemoveRecord &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Scatter3DController__InsertRemoveRecord(
    QList<Scatter3DController::InsertRemoveRecord> *self,
    const Scatter3DController::InsertRemoveRecord *element) {
  self->append(*element);
}

//  qsizetype QList<Scatter3DController::InsertRemoveRecord>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Scatter3DController__InsertRemoveRecord(
    const QList<Scatter3DController::InsertRemoveRecord> *self) {
  return self->size();
}

//  const Scatter3DController::InsertRemoveRecord
//      &QList<Scatter3DController::InsertRemoveRecord>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
Scatter3DController::InsertRemoveRecord *ritual_list_at_Scatter3DController__InsertRemoveRecord(
    const QList<Scatter3DController::InsertRemoveRecord> *self,
    long long index) {
  return new Scatter3DController::InsertRemoveRecord(self->at(index));
}

//  QList<Scatter3DController::InsertRemoveRecord>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Scatter3DController__InsertRemoveRecord(
    QList<Scatter3DController::InsertRemoveRecord> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  Scatter3DController::InsertRemoveRecord::~InsertRemoveRecord()
extern "C" Q_DECL_EXPORT
void ritual_ZN19Scatter3DController18InsertRemoveRecordD1Ev(
    Scatter3DController::InsertRemoveRecord *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Scatter3DController::InsertRemoveRecord, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Scatter3DController_InsertRemoveRecord() {
  return new QMetaType(QMetaType::fromType<Scatter3DController::InsertRemoveRecord>());
}

//  the QMetaType of QList<Scatter3DController::InsertRemoveRecord>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Scatter3DController__InsertRemoveRecord() {
  return new QMetaType(QMetaType::fromType<QList<Scatter3DController::InsertRemoveRecord>>());
}

//  the QMetaSequence of QList<Scatter3DController::InsertRemoveRecord>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Scatter3DController__InsertRemoveRecord() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Scatter3DController::InsertRemoveRecord>>());
}
