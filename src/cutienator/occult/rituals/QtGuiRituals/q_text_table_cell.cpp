//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtexttable.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtexttable.h>
#include <QtGui/qtextformat.h>
#include <QtGui/qtextcursor.h>
#include <QtGui/qtextobject.h>

//  QTextTableCell::QTextTableCell()
extern "C" Q_DECL_EXPORT
QTextTableCell *ritual_ZN14QTextTableCellC1Ev() {
  return new QTextTableCell();
}

//  QTextTableCell::~QTextTableCell()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QTextTableCellD1Ev(QTextTableCell *self) {
  delete self;
}

//  QTextTableCell::QTextTableCell(const QTextTableCell &o)
extern "C" Q_DECL_EXPORT
QTextTableCell *ritual_ZN14QTextTableCellC1ERKS_(const QTextTableCell *o) {
  return new QTextTableCell(*o);
}

//  QTextTableCell &QTextTableCell::operator=(const QTextTableCell &o)
extern "C" Q_DECL_EXPORT
QTextTableCell *ritual_ZN14QTextTableCellaSERKS_(
    QTextTableCell *self,
    const QTextTableCell *o) {
  return &(self->operator=(*o));
}

//  void QTextTableCell::setFormat(const QTextCharFormat &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QTextTableCell9setFormatERK15QTextCharFormat(
    QTextTableCell *self,
    const QTextCharFormat *format) {
  self->setFormat(*format);
}

//  QTextCharFormat QTextTableCell::format() const
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_ZNK14QTextTableCell6formatEv(
    const QTextTableCell *self) {
  return new QTextCharFormat(self->format());
}

//  int QTextTableCell::row() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QTextTableCell3rowEv(const QTextTableCell *self) {
  return self->row();
}

//  int QTextTableCell::column() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QTextTableCell6columnEv(const QTextTableCell *self) {
  return self->column();
}

//  int QTextTableCell::rowSpan() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QTextTableCell7rowSpanEv(const QTextTableCell *self) {
  return self->rowSpan();
}

//  int QTextTableCell::columnSpan() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QTextTableCell10columnSpanEv(const QTextTableCell *self) {
  return self->columnSpan();
}

//  bool QTextTableCell::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QTextTableCell7isValidEv(const QTextTableCell *self) {
  return self->isValid();
}

//  QTextCursor QTextTableCell::firstCursorPosition() const
extern "C" Q_DECL_EXPORT
QTextCursor *ritual_ZNK14QTextTableCell19firstCursorPositionEv(
    const QTextTableCell *self) {
  return new QTextCursor(self->firstCursorPosition());
}

//  QTextCursor QTextTableCell::lastCursorPosition() const
extern "C" Q_DECL_EXPORT
QTextCursor *ritual_ZNK14QTextTableCell18lastCursorPositionEv(
    const QTextTableCell *self) {
  return new QTextCursor(self->lastCursorPosition());
}

//  int QTextTableCell::firstPosition() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QTextTableCell13firstPositionEv(const QTextTableCell *self) {
  return self->firstPosition();
}

//  int QTextTableCell::lastPosition() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QTextTableCell12lastPositionEv(const QTextTableCell *self) {
  return self->lastPosition();
}

//  bool QTextTableCell::operator==(const QTextTableCell &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QTextTableCelleqERKS_(
    const QTextTableCell *self,
    const QTextTableCell *other) {
  return self->operator==(*other);
}

//  bool QTextTableCell::operator!=(const QTextTableCell &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QTextTableCellneERKS_(
    const QTextTableCell *self,
    const QTextTableCell *other) {
  return self->operator!=(*other);
}

//  QTextFrame::iterator QTextTableCell::begin() const
extern "C" Q_DECL_EXPORT
QTextFrame::iterator *ritual_ZNK14QTextTableCell5beginEv(
    const QTextTableCell *self) {
  return new QTextFrame::iterator(self->begin());
}

//  QTextFrame::iterator QTextTableCell::end() const
extern "C" Q_DECL_EXPORT
QTextFrame::iterator *ritual_ZNK14QTextTableCell3endEv(
    const QTextTableCell *self) {
  return new QTextFrame::iterator(self->end());
}

//  int QTextTableCell::tableCellFormatIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QTextTableCell20tableCellFormatIndexEv(
    const QTextTableCell *self) {
  return self->tableCellFormatIndex();
}

//  QTextTableCell::QTextTableCell(const QTextTable *t, int f)
extern "C" Q_DECL_EXPORT
QTextTableCell *ritual_ZN14QTextTableCellC1EPK10QTextTablei(
    const QTextTable *t,
    int f) {
  return new QTextTableCell(t, f);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const QTextTable * QTextTableCell::table
extern "C" Q_DECL_EXPORT
const QTextTable *ritual_get_14QTextTableCell5table(QTextTableCell *self) {
  return self->table;
}

//  writes the data member const QTextTable * QTextTableCell::table
extern "C" Q_DECL_EXPORT
void ritual_set_14QTextTableCell5table(
    QTextTableCell *self,
    const QTextTable *value) {
  self->table = value;
}

//  reads the data member int QTextTableCell::fragment
extern "C" Q_DECL_EXPORT
int ritual_get_14QTextTableCell8fragment(QTextTableCell *self) {
  return self->fragment;
}

//  writes the data member int QTextTableCell::fragment
extern "C" Q_DECL_EXPORT
void ritual_set_14QTextTableCell8fragment(QTextTableCell *self, int value) {
  self->fragment = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextTableCell, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextTableCell() {
  return new QMetaType(QMetaType::fromType<QTextTableCell>());
}
