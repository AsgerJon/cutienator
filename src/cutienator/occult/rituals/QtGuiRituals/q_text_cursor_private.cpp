//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextcursor_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextcursor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qtextformat.h>
#include <QtGui/qtextobject.h>
#include <QtGui/qtextcursor.h>

//  QTextCursorPrivate::QTextCursorPrivate(QTextDocumentPrivate *p)
extern "C" Q_DECL_EXPORT
QTextCursorPrivate *ritual_ZN18QTextCursorPrivateC1EP20QTextDocumentPrivate(
    QTextDocumentPrivate *p) {
  return new QTextCursorPrivate(p);
}

//  QTextCursorPrivate::QTextCursorPrivate(const QTextCursorPrivate &rhs)
extern "C" Q_DECL_EXPORT
QTextCursorPrivate *ritual_ZN18QTextCursorPrivateC1ERKS_(
    const QTextCursorPrivate *rhs) {
  return new QTextCursorPrivate(*rhs);
}

//  QTextCursorPrivate::~QTextCursorPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextCursorPrivateD1Ev(QTextCursorPrivate *self) {
  delete self;
}

//  QTextCursorPrivate *QTextCursorPrivate::getPrivate(QTextCursor *c)
extern "C" Q_DECL_EXPORT
QTextCursorPrivate *ritual_ZN18QTextCursorPrivate10getPrivateEP11QTextCursor(
    QTextCursor *c) {
  return QTextCursorPrivate::getPrivate(c);
}

//  AdjustResult QTextCursorPrivate::adjustPosition(int positionOfChange, int
//      charsAddedOrRemoved, QTextUndoCommand::Operation op)
extern "C" Q_DECL_EXPORT
QTextCursorPrivate::AdjustResult ritual_ZN18QTextCursorPrivate14adjustPositionEiiN16QTextUndoCommand9OperationE(
    QTextCursorPrivate *self,
    int positionOfChange,
    int charsAddedOrRemoved,
    QTextUndoCommand::Operation op) {
  return self->adjustPosition(positionOfChange, charsAddedOrRemoved, op);
}

//  void QTextCursorPrivate::adjustCursor(QTextCursor::MoveOperation m)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextCursorPrivate12adjustCursorEN11QTextCursor13MoveOperationE(
    QTextCursorPrivate *self,
    QTextCursor::MoveOperation m) {
  self->adjustCursor(m);
}

//  void QTextCursorPrivate::remove()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextCursorPrivate6removeEv(QTextCursorPrivate *self) {
  self->remove();
}

//  void QTextCursorPrivate::clearCells(QTextTable *table, int startRow, int
//      startCol, int numRows, int numCols, QTextUndoCommand::Operation op)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextCursorPrivate10clearCellsEP10QTextTableiiiiN16QTextUndoCommand9OperationE(
    QTextCursorPrivate *self,
    QTextTable *table,
    int startRow,
    int startCol,
    int numRows,
    int numCols,
    QTextUndoCommand::Operation op) {
  self->clearCells(table, startRow, startCol, numRows, numCols, op);
}

//  bool QTextCursorPrivate::setPosition(int newPosition)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QTextCursorPrivate11setPositionEi(
    QTextCursorPrivate *self,
    int newPosition) {
  return self->setPosition(newPosition);
}

//  void QTextCursorPrivate::setX()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextCursorPrivate4setXEv(QTextCursorPrivate *self) {
  self->setX();
}

//  bool QTextCursorPrivate::canDelete(int pos) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QTextCursorPrivate9canDeleteEi(
    const QTextCursorPrivate *self,
    int pos) {
  return self->canDelete(pos);
}

//  void QTextCursorPrivate::insertBlock(const QTextBlockFormat &format,
//      const QTextCharFormat &charFormat)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextCursorPrivate11insertBlockERK16QTextBlockFormatRK15QTextCharFormat(
    QTextCursorPrivate *self,
    const QTextBlockFormat *format,
    const QTextCharFormat *charFormat) {
  self->insertBlock(*format, *charFormat);
}

//  bool QTextCursorPrivate::movePosition(QTextCursor::MoveOperation op,
//      QTextCursor::MoveMode mode)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QTextCursorPrivate12movePositionEN11QTextCursor13MoveOperationENS0_8MoveModeE(
    QTextCursorPrivate *self,
    QTextCursor::MoveOperation op,
    QTextCursor::MoveMode mode) {
  return self->movePosition(op, mode);
}

//  QTextBlock QTextCursorPrivate::block() const
extern "C" Q_DECL_EXPORT
QTextBlock *ritual_ZNK18QTextCursorPrivate5blockEv(
    const QTextCursorPrivate *self) {
  return new QTextBlock(self->block());
}

//  QTextBlockFormat QTextCursorPrivate::blockFormat() const
extern "C" Q_DECL_EXPORT
QTextBlockFormat *ritual_ZNK18QTextCursorPrivate11blockFormatEv(
    const QTextCursorPrivate *self) {
  return new QTextBlockFormat(self->blockFormat());
}

//  QTextLayout *QTextCursorPrivate::blockLayout(QTextBlock &block) const
extern "C" Q_DECL_EXPORT
QTextLayout *ritual_ZNK18QTextCursorPrivate11blockLayoutER10QTextBlock(
    const QTextCursorPrivate *self,
    QTextBlock *block) {
  return self->blockLayout(*block);
}

//  QTextTable *QTextCursorPrivate::complexSelectionTable() const
extern "C" Q_DECL_EXPORT
QTextTable *ritual_ZNK18QTextCursorPrivate21complexSelectionTableEv(
    const QTextCursorPrivate *self) {
  return self->complexSelectionTable();
}

//  void QTextCursorPrivate::selectedTableCells(int *firstRow, int *numRows,
//      int *firstColumn, int *numColumns) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18QTextCursorPrivate18selectedTableCellsEPiS0_S0_S0_(
    const QTextCursorPrivate *self,
    int *firstRow,
    int *numRows,
    int *firstColumn,
    int *numColumns) {
  self->selectedTableCells(firstRow, numRows, firstColumn, numColumns);
}

//  void QTextCursorPrivate::setBlockCharFormat(const QTextCharFormat
//      &format, QTextDocumentPrivate::FormatChangeMode changeMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextCursorPrivate18setBlockCharFormatERK15QTextCharFormatN20QTextDocumentPrivate16FormatChangeModeE(
    QTextCursorPrivate *self,
    const QTextCharFormat *format,
    QTextDocumentPrivate::FormatChangeMode changeMode) {
  self->setBlockCharFormat(*format, changeMode);
}

//  void QTextCursorPrivate::setBlockFormat(const QTextBlockFormat &format,
//      QTextDocumentPrivate::FormatChangeMode changeMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextCursorPrivate14setBlockFormatERK16QTextBlockFormatN20QTextDocumentPrivate16FormatChangeModeE(
    QTextCursorPrivate *self,
    const QTextBlockFormat *format,
    QTextDocumentPrivate::FormatChangeMode changeMode) {
  self->setBlockFormat(*format, changeMode);
}

//  void QTextCursorPrivate::setCharFormat(const QTextCharFormat &format,
//      QTextDocumentPrivate::FormatChangeMode changeMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextCursorPrivate13setCharFormatERK15QTextCharFormatN20QTextDocumentPrivate16FormatChangeModeE(
    QTextCursorPrivate *self,
    const QTextCharFormat *format,
    QTextDocumentPrivate::FormatChangeMode changeMode) {
  self->setCharFormat(*format, changeMode);
}

//  void QTextCursorPrivate::aboutToRemoveCell(int from, int to)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextCursorPrivate17aboutToRemoveCellEii(
    QTextCursorPrivate *self,
    int from,
    int to) {
  self->aboutToRemoveCell(from, to);
}

//  QTextCursor QTextCursorPrivate::fromPosition(QTextDocumentPrivate *d, int
//      pos)
extern "C" Q_DECL_EXPORT
QTextCursor *ritual_ZN18QTextCursorPrivate12fromPositionEP20QTextDocumentPrivatei(
    QTextDocumentPrivate *d,
    int pos) {
  return new QTextCursor(QTextCursorPrivate::fromPosition(d, pos));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QTextDocumentPrivate * QTextCursorPrivate::priv
extern "C" Q_DECL_EXPORT
QTextDocumentPrivate *ritual_get_18QTextCursorPrivate4priv(
    QTextCursorPrivate *self) {
  return self->priv;
}

//  writes the data member QTextDocumentPrivate * QTextCursorPrivate::priv
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextCursorPrivate4priv(
    QTextCursorPrivate *self,
    QTextDocumentPrivate *value) {
  self->priv = value;
}

//  reads the data member qreal QTextCursorPrivate::x
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QTextCursorPrivate1x(QTextCursorPrivate *self) {
  return self->x;
}

//  writes the data member qreal QTextCursorPrivate::x
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextCursorPrivate1x(
    QTextCursorPrivate *self,
    qreal value) {
  self->x = value;
}

//  reads the data member int QTextCursorPrivate::position
extern "C" Q_DECL_EXPORT
int ritual_get_18QTextCursorPrivate8position(QTextCursorPrivate *self) {
  return self->position;
}

//  writes the data member int QTextCursorPrivate::position
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextCursorPrivate8position(
    QTextCursorPrivate *self,
    int value) {
  self->position = value;
}

//  reads the data member int QTextCursorPrivate::anchor
extern "C" Q_DECL_EXPORT
int ritual_get_18QTextCursorPrivate6anchor(QTextCursorPrivate *self) {
  return self->anchor;
}

//  writes the data member int QTextCursorPrivate::anchor
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextCursorPrivate6anchor(
    QTextCursorPrivate *self,
    int value) {
  self->anchor = value;
}

//  reads the data member int QTextCursorPrivate::adjusted_anchor
extern "C" Q_DECL_EXPORT
int ritual_get_18QTextCursorPrivate15adjusted_anchor(
    QTextCursorPrivate *self) {
  return self->adjusted_anchor;
}

//  writes the data member int QTextCursorPrivate::adjusted_anchor
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextCursorPrivate15adjusted_anchor(
    QTextCursorPrivate *self,
    int value) {
  self->adjusted_anchor = value;
}

//  reads the data member int QTextCursorPrivate::currentCharFormat
extern "C" Q_DECL_EXPORT
int ritual_get_18QTextCursorPrivate17currentCharFormat(
    QTextCursorPrivate *self) {
  return self->currentCharFormat;
}

//  writes the data member int QTextCursorPrivate::currentCharFormat
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextCursorPrivate17currentCharFormat(
    QTextCursorPrivate *self,
    int value) {
  self->currentCharFormat = value;
}

//  reads the data member uint QTextCursorPrivate::visualNavigation
extern "C" Q_DECL_EXPORT
uint ritual_get_18QTextCursorPrivate16visualNavigation(
    QTextCursorPrivate *self) {
  return self->visualNavigation;
}

//  writes the data member uint QTextCursorPrivate::visualNavigation
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextCursorPrivate16visualNavigation(
    QTextCursorPrivate *self,
    uint value) {
  self->visualNavigation = value;
}

//  reads the data member uint QTextCursorPrivate::keepPositionOnInsert
extern "C" Q_DECL_EXPORT
uint ritual_get_18QTextCursorPrivate20keepPositionOnInsert(
    QTextCursorPrivate *self) {
  return self->keepPositionOnInsert;
}

//  writes the data member uint QTextCursorPrivate::keepPositionOnInsert
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextCursorPrivate20keepPositionOnInsert(
    QTextCursorPrivate *self,
    uint value) {
  self->keepPositionOnInsert = value;
}

//  reads the data member uint QTextCursorPrivate::changed
extern "C" Q_DECL_EXPORT
uint ritual_get_18QTextCursorPrivate7changed(QTextCursorPrivate *self) {
  return self->changed;
}

//  writes the data member uint QTextCursorPrivate::changed
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextCursorPrivate7changed(
    QTextCursorPrivate *self,
    uint value) {
  self->changed = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QTextCursorPrivate *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QTextCursorPrivate *> *ritual_qset_make_QTextCursorPrivate_ptr() {
  return new QSet<QTextCursorPrivate *>();
}

//  void QSet<QTextCursorPrivate *>::insert(const QTextCursorPrivate *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QTextCursorPrivate_ptr(
    QSet<QTextCursorPrivate *> *self,
    QTextCursorPrivate *element) {
  self->insert(element);
}

//  qsizetype QSet<QTextCursorPrivate *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QTextCursorPrivate_ptr(
    const QSet<QTextCursorPrivate *> *self) {
  return self->size();
}

//  const QTextCursorPrivate * &QSet<QTextCursorPrivate
//      *>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QTextCursorPrivate *ritual_qset_at_QTextCursorPrivate_ptr(
    const QSet<QTextCursorPrivate *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QTextCursorPrivate *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QTextCursorPrivate_ptr(
    QSet<QTextCursorPrivate *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextCursorPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextCursorPrivate() {
  return new QMetaType(QMetaType::fromType<QTextCursorPrivate>());
}

//  the QMetaType of QSet<QTextCursorPrivate *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QTextCursorPrivate_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QTextCursorPrivate *>>());
}

//  the QMetaSequence of QSet<QTextCursorPrivate *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QTextCursorPrivate_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QTextCursorPrivate *>>());
}
