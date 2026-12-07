//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qtablewidget.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)
#include <QtWidgets/qtablewidget.h>
#include <QtCore/qlist.h>

//  QTableWidgetSelectionRange::QTableWidgetSelectionRange()
extern "C" Q_DECL_EXPORT
QTableWidgetSelectionRange *ritual_ZN26QTableWidgetSelectionRangeC1Ev() {
  return new QTableWidgetSelectionRange();
}

//  QTableWidgetSelectionRange::QTableWidgetSelectionRange(int top, int left,
//      int bottom, int right)
extern "C" Q_DECL_EXPORT
QTableWidgetSelectionRange *ritual_ZN26QTableWidgetSelectionRangeC1Eiiii(
    int top,
    int left,
    int bottom,
    int right) {
  return new QTableWidgetSelectionRange(top, left, bottom, right);
}

//  bool operator==(const QTableWidgetSelectionRange &lhs, const
//      QTableWidgetSelectionRange &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK26QTableWidgetSelectionRangeS1_(
    const QTableWidgetSelectionRange *lhs,
    const QTableWidgetSelectionRange *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QTableWidgetSelectionRange &lhs, const
//      QTableWidgetSelectionRange &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK26QTableWidgetSelectionRangeS1_(
    const QTableWidgetSelectionRange *lhs,
    const QTableWidgetSelectionRange *rhs) {
  return operator!=(*lhs, *rhs);
}

//  int QTableWidgetSelectionRange::topRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QTableWidgetSelectionRange6topRowEv(
    const QTableWidgetSelectionRange *self) {
  return self->topRow();
}

//  int QTableWidgetSelectionRange::bottomRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QTableWidgetSelectionRange9bottomRowEv(
    const QTableWidgetSelectionRange *self) {
  return self->bottomRow();
}

//  int QTableWidgetSelectionRange::leftColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QTableWidgetSelectionRange10leftColumnEv(
    const QTableWidgetSelectionRange *self) {
  return self->leftColumn();
}

//  int QTableWidgetSelectionRange::rightColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QTableWidgetSelectionRange11rightColumnEv(
    const QTableWidgetSelectionRange *self) {
  return self->rightColumn();
}

//  int QTableWidgetSelectionRange::rowCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QTableWidgetSelectionRange8rowCountEv(
    const QTableWidgetSelectionRange *self) {
  return self->rowCount();
}

//  int QTableWidgetSelectionRange::columnCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QTableWidgetSelectionRange11columnCountEv(
    const QTableWidgetSelectionRange *self) {
  return self->columnCount();
}

//  QTableWidgetSelectionRange::~QTableWidgetSelectionRange()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QTableWidgetSelectionRangeD1Ev(
    QTableWidgetSelectionRange *self) {
  delete self;
}

//  QList<QTableWidgetSelectionRange>::QList()
extern "C" Q_DECL_EXPORT
QList<QTableWidgetSelectionRange> *ritual_list_make_QTableWidgetSelectionRange() {
  return new QList<QTableWidgetSelectionRange>();
}

//  void QList<QTableWidgetSelectionRange>::append(const
//      QTableWidgetSelectionRange &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTableWidgetSelectionRange(
    QList<QTableWidgetSelectionRange> *self,
    const QTableWidgetSelectionRange *element) {
  self->append(*element);
}

//  qsizetype QList<QTableWidgetSelectionRange>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTableWidgetSelectionRange(
    const QList<QTableWidgetSelectionRange> *self) {
  return self->size();
}

//  const QTableWidgetSelectionRange
//      &QList<QTableWidgetSelectionRange>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QTableWidgetSelectionRange *ritual_list_at_QTableWidgetSelectionRange(
    const QList<QTableWidgetSelectionRange> *self,
    long long index) {
  return new QTableWidgetSelectionRange(self->at(index));
}

//  QList<QTableWidgetSelectionRange>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTableWidgetSelectionRange(
    QList<QTableWidgetSelectionRange> *self) {
  delete self;
}

#endif  // QT_CONFIG(tablewidget)
#endif  // QT_CONFIG(tablewidget)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)

//  QTableWidgetSelectionRange::QTableWidgetSelectionRange(const
//      QTableWidgetSelectionRange &other)
extern "C" Q_DECL_EXPORT
QTableWidgetSelectionRange *ritual_ZN26QTableWidgetSelectionRangeC1ERKS_(
    const QTableWidgetSelectionRange *other) {
  return new QTableWidgetSelectionRange(*other);
}

//  reads the data member int QTableWidgetSelectionRange::m_top
extern "C" Q_DECL_EXPORT
int ritual_get_26QTableWidgetSelectionRange5m_top(
    QTableWidgetSelectionRange *self) {
  return self->m_top;
}

//  writes the data member int QTableWidgetSelectionRange::m_top
extern "C" Q_DECL_EXPORT
void ritual_set_26QTableWidgetSelectionRange5m_top(
    QTableWidgetSelectionRange *self,
    int value) {
  self->m_top = value;
}

//  reads the data member int QTableWidgetSelectionRange::m_left
extern "C" Q_DECL_EXPORT
int ritual_get_26QTableWidgetSelectionRange6m_left(
    QTableWidgetSelectionRange *self) {
  return self->m_left;
}

//  writes the data member int QTableWidgetSelectionRange::m_left
extern "C" Q_DECL_EXPORT
void ritual_set_26QTableWidgetSelectionRange6m_left(
    QTableWidgetSelectionRange *self,
    int value) {
  self->m_left = value;
}

//  reads the data member int QTableWidgetSelectionRange::m_bottom
extern "C" Q_DECL_EXPORT
int ritual_get_26QTableWidgetSelectionRange8m_bottom(
    QTableWidgetSelectionRange *self) {
  return self->m_bottom;
}

//  writes the data member int QTableWidgetSelectionRange::m_bottom
extern "C" Q_DECL_EXPORT
void ritual_set_26QTableWidgetSelectionRange8m_bottom(
    QTableWidgetSelectionRange *self,
    int value) {
  self->m_bottom = value;
}

//  reads the data member int QTableWidgetSelectionRange::m_right
extern "C" Q_DECL_EXPORT
int ritual_get_26QTableWidgetSelectionRange7m_right(
    QTableWidgetSelectionRange *self) {
  return self->m_right;
}

//  writes the data member int QTableWidgetSelectionRange::m_right
extern "C" Q_DECL_EXPORT
void ritual_set_26QTableWidgetSelectionRange7m_right(
    QTableWidgetSelectionRange *self,
    int value) {
  self->m_right = value;
}

#endif  // QT_CONFIG(tablewidget)
#endif  // QT_CONFIG(tablewidget)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)

//  the QMetaType of QTableWidgetSelectionRange, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTableWidgetSelectionRange() {
  return new QMetaType(QMetaType::fromType<QTableWidgetSelectionRange>());
}

//  the QMetaType of QList<QTableWidgetSelectionRange>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTableWidgetSelectionRange() {
  return new QMetaType(QMetaType::fromType<QList<QTableWidgetSelectionRange>>());
}

//  the QMetaSequence of QList<QTableWidgetSelectionRange>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTableWidgetSelectionRange() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTableWidgetSelectionRange>>());
}

#endif  // QT_CONFIG(tablewidget)
#endif  // QT_CONFIG(tablewidget)
