//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qrangemodel_impl.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(rangemodel)
#if !defined(Q_QDOC)
#include <QtCore/qrangemodel.h>

//  QRangeModelDetails::DroppedEntryCell::DroppedEntryCell()
extern "C" Q_DECL_EXPORT
QRangeModelDetails::DroppedEntryCell *ritual_ZN18QRangeModelDetails16DroppedEntryCellC1Ev() {
  return new QRangeModelDetails::DroppedEntryCell();
}

//  QRangeModelDetails::DroppedEntryCell::DroppedEntryCell(int row, int
//      column)
extern "C" Q_DECL_EXPORT
QRangeModelDetails::DroppedEntryCell *ritual_ZN18QRangeModelDetails16DroppedEntryCellC1Eii(
    int row,
    int column) {
  return new QRangeModelDetails::DroppedEntryCell(row, column);
}

//  bool operator==(const DroppedEntryCell &lhs, const DroppedEntryCell &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QRangeModelDetailseqERKNS_16DroppedEntryCellES2_(
    const QRangeModelDetails::DroppedEntryCell *lhs,
    const QRangeModelDetails::DroppedEntryCell *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const DroppedEntryCell &lhs, const DroppedEntryCell &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QRangeModelDetailsneERKNS_16DroppedEntryCellES2_(
    const QRangeModelDetails::DroppedEntryCell *lhs,
    const QRangeModelDetails::DroppedEntryCell *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QRangeModelDetails::DroppedEntryCell::~DroppedEntryCell()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QRangeModelDetails16DroppedEntryCellD1Ev(
    QRangeModelDetails::DroppedEntryCell *self) {
  delete self;
}

#endif  // !defined(Q_QDOC)
#endif  // QT_CONFIG(rangemodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(rangemodel)
#if !defined(Q_QDOC)

//  QRangeModelDetails::DroppedEntryCell::DroppedEntryCell(const
//      QRangeModelDetails::DroppedEntryCell &other)
extern "C" Q_DECL_EXPORT
QRangeModelDetails::DroppedEntryCell *ritual_ZN18QRangeModelDetails16DroppedEntryCellC1ERKS0_(
    const QRangeModelDetails::DroppedEntryCell *other) {
  return new QRangeModelDetails::DroppedEntryCell(*other);
}

//  reads the data member int QRangeModelDetails::DroppedEntryCell::m_row
extern "C" Q_DECL_EXPORT
int ritual_get_18QRangeModelDetails16DroppedEntryCell5m_row(
    QRangeModelDetails::DroppedEntryCell *self) {
  return self->m_row;
}

//  writes the data member int QRangeModelDetails::DroppedEntryCell::m_row
extern "C" Q_DECL_EXPORT
void ritual_set_18QRangeModelDetails16DroppedEntryCell5m_row(
    QRangeModelDetails::DroppedEntryCell *self,
    int value) {
  self->m_row = value;
}

//  reads the data member int QRangeModelDetails::DroppedEntryCell::m_column
extern "C" Q_DECL_EXPORT
int ritual_get_18QRangeModelDetails16DroppedEntryCell8m_column(
    QRangeModelDetails::DroppedEntryCell *self) {
  return self->m_column;
}

//  writes the data member int QRangeModelDetails::DroppedEntryCell::m_column
extern "C" Q_DECL_EXPORT
void ritual_set_18QRangeModelDetails16DroppedEntryCell8m_column(
    QRangeModelDetails::DroppedEntryCell *self,
    int value) {
  self->m_column = value;
}

#endif  // !defined(Q_QDOC)
#endif  // QT_CONFIG(rangemodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(rangemodel)
#if !defined(Q_QDOC)

//  the QMetaType of QRangeModelDetails::DroppedEntryCell, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRangeModelDetails_DroppedEntryCell() {
  return new QMetaType(QMetaType::fromType<QRangeModelDetails::DroppedEntryCell>());
}

#endif  // !defined(Q_QDOC)
#endif  // QT_CONFIG(rangemodel)
