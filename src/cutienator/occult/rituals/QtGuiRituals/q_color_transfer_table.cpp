//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcolortransfertable_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qcolortransfertable_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QColorTransferTable::QColorTransferTable()
extern "C" Q_DECL_EXPORT
QColorTransferTable *ritual_ZN19QColorTransferTableC1Ev() {
  return new QColorTransferTable();
}

//  QColorTransferTable::QColorTransferTable(uint32_t size, const
//      QList<uint8_t> &table, Type type)
extern "C" Q_DECL_EXPORT
QColorTransferTable *ritual_ZN19QColorTransferTableC1EjRK5QListIhENS_4TypeE(
    uint32_t size,
    const QList<uint8_t> *table,
    QColorTransferTable::Type type) {
  return new QColorTransferTable(size, *table, type);
}

//  QColorTransferTable::QColorTransferTable(uint32_t size, const
//      QList<uint16_t> &table, Type type)
extern "C" Q_DECL_EXPORT
QColorTransferTable *ritual_ZN19QColorTransferTableC1EjRK5QListItENS_4TypeE(
    uint32_t size,
    const QList<uint16_t> *table,
    QColorTransferTable::Type type) {
  return new QColorTransferTable(size, *table, type);
}

//  bool QColorTransferTable::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QColorTransferTable7isEmptyEv(
    const QColorTransferTable *self) {
  return self->isEmpty();
}

//  bool QColorTransferTable::isIdentity() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QColorTransferTable10isIdentityEv(
    const QColorTransferTable *self) {
  return self->isIdentity();
}

//  bool QColorTransferTable::checkValidity() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QColorTransferTable13checkValidityEv(
    const QColorTransferTable *self) {
  return self->checkValidity();
}

//  bool QColorTransferTable::checkInvertibility() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QColorTransferTable18checkInvertibilityEv(
    const QColorTransferTable *self) {
  return self->checkInvertibility();
}

//  float QColorTransferTable::apply(float x) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK19QColorTransferTable5applyEf(
    const QColorTransferTable *self,
    float x) {
  return self->apply(x);
}

//  float QColorTransferTable::applyInverse(float x, float resultLargerThan)
//      const
extern "C" Q_DECL_EXPORT
float ritual_ZNK19QColorTransferTable12applyInverseEff(
    const QColorTransferTable *self,
    float x,
    float resultLargerThan) {
  return self->applyInverse(x, resultLargerThan);
}

//  bool QColorTransferTable::asColorTransferFunction(QColorTransferFunction
//      *transferFn)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QColorTransferTable23asColorTransferFunctionEP22QColorTransferFunction(
    QColorTransferTable *self,
    QColorTransferFunction *transferFn) {
  return self->asColorTransferFunction(transferFn);
}

//  bool operator!=(const QColorTransferTable &t1, const QColorTransferTable
//      &t2)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK19QColorTransferTableS1_(
    const QColorTransferTable *t1,
    const QColorTransferTable *t2) {
  return operator!=(*t1, *t2);
}

//  bool operator==(const QColorTransferTable &t1, const QColorTransferTable
//      &t2)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK19QColorTransferTableS1_(
    const QColorTransferTable *t1,
    const QColorTransferTable *t2) {
  return operator==(*t1, *t2);
}

//  QColorTransferTable::~QColorTransferTable()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QColorTransferTableD1Ev(QColorTransferTable *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QColorTransferTable::QColorTransferTable(const QColorTransferTable
//      &other)
extern "C" Q_DECL_EXPORT
QColorTransferTable *ritual_ZN19QColorTransferTableC1ERKS_(
    const QColorTransferTable *other) {
  return new QColorTransferTable(*other);
}

//  reads the data member Type QColorTransferTable::m_type
extern "C" Q_DECL_EXPORT
QColorTransferTable::Type ritual_get_19QColorTransferTable6m_type(
    QColorTransferTable *self) {
  return self->m_type;
}

//  writes the data member Type QColorTransferTable::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_19QColorTransferTable6m_type(
    QColorTransferTable *self,
    QColorTransferTable::Type value) {
  self->m_type = value;
}

//  reads the data member uint32_t QColorTransferTable::m_tableSize
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_19QColorTransferTable11m_tableSize(
    QColorTransferTable *self) {
  return self->m_tableSize;
}

//  writes the data member uint32_t QColorTransferTable::m_tableSize
extern "C" Q_DECL_EXPORT
void ritual_set_19QColorTransferTable11m_tableSize(
    QColorTransferTable *self,
    uint32_t value) {
  self->m_tableSize = value;
}

//  reads the data member QList<uint8_t> QColorTransferTable::m_table8
extern "C" Q_DECL_EXPORT
QList<unsigned char> *ritual_get_19QColorTransferTable8m_table8(
    QColorTransferTable *self) {
  return &self->m_table8;
}

//  writes the data member QList<uint8_t> QColorTransferTable::m_table8
extern "C" Q_DECL_EXPORT
void ritual_set_19QColorTransferTable8m_table8(
    QColorTransferTable *self,
    const QList<unsigned char> *value) {
  self->m_table8 = *value;
}

//  reads the data member QList<uint16_t> QColorTransferTable::m_table16
extern "C" Q_DECL_EXPORT
QList<unsigned short> *ritual_get_19QColorTransferTable9m_table16(
    QColorTransferTable *self) {
  return &self->m_table16;
}

//  writes the data member QList<uint16_t> QColorTransferTable::m_table16
extern "C" Q_DECL_EXPORT
void ritual_set_19QColorTransferTable9m_table16(
    QColorTransferTable *self,
    const QList<unsigned short> *value) {
  self->m_table16 = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QColorTransferTable, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QColorTransferTable() {
  return new QMetaType(QMetaType::fromType<QColorTransferTable>());
}
