//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qtextedit.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(textedit)
#if QT_CONFIG(textedit)
#include <QtWidgets/qtextedit.h>
#include <QtGui/qtextcursor.h>
#include <QtGui/qtextformat.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetatype.h>

//  QTextEdit::ExtraSelection::ExtraSelection()
extern "C" Q_DECL_EXPORT
QTextEdit::ExtraSelection *ritual_ZN9QTextEdit14ExtraSelectionC1Ev() {
  return new QTextEdit::ExtraSelection();
}

//  QTextEdit::ExtraSelection::ExtraSelection(const QTextEdit::ExtraSelection
//      &other)
extern "C" Q_DECL_EXPORT
QTextEdit::ExtraSelection *ritual_ZN9QTextEdit14ExtraSelectionC1ERKS0_(
    const QTextEdit::ExtraSelection *other) {
  return new QTextEdit::ExtraSelection(*other);
}

//  QTextEdit::ExtraSelection::~ExtraSelection()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTextEdit14ExtraSelectionD1Ev(
    QTextEdit::ExtraSelection *self) {
  delete self;
}

//  reads the data member QTextCursor QTextEdit::ExtraSelection::cursor
extern "C" Q_DECL_EXPORT
QTextCursor *ritual_get_9QTextEdit14ExtraSelection6cursor(
    QTextEdit::ExtraSelection *self) {
  return &self->cursor;
}

//  writes the data member QTextCursor QTextEdit::ExtraSelection::cursor
extern "C" Q_DECL_EXPORT
void ritual_set_9QTextEdit14ExtraSelection6cursor(
    QTextEdit::ExtraSelection *self,
    const QTextCursor *value) {
  self->cursor = *value;
}

//  reads the data member QTextCharFormat QTextEdit::ExtraSelection::format
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_get_9QTextEdit14ExtraSelection6format(
    QTextEdit::ExtraSelection *self) {
  return &self->format;
}

//  writes the data member QTextCharFormat QTextEdit::ExtraSelection::format
extern "C" Q_DECL_EXPORT
void ritual_set_9QTextEdit14ExtraSelection6format(
    QTextEdit::ExtraSelection *self,
    const QTextCharFormat *value) {
  self->format = *value;
}

//  the QMetaType of QTextEdit::ExtraSelection, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextEdit_ExtraSelection() {
  return new QMetaType(QMetaType::fromType<QTextEdit::ExtraSelection>());
}

//  QList<QTextEdit::ExtraSelection>::QList()
extern "C" Q_DECL_EXPORT
QList<QTextEdit::ExtraSelection> *ritual_list_make_QTextEdit__ExtraSelection() {
  return new QList<QTextEdit::ExtraSelection>();
}

//  void QList<QTextEdit::ExtraSelection>::append(const
//      QTextEdit::ExtraSelection &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTextEdit__ExtraSelection(
    QList<QTextEdit::ExtraSelection> *self,
    const QTextEdit::ExtraSelection *element) {
  self->append(*element);
}

//  qsizetype QList<QTextEdit::ExtraSelection>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTextEdit__ExtraSelection(
    const QList<QTextEdit::ExtraSelection> *self) {
  return self->size();
}

//  const QTextEdit::ExtraSelection
//      &QList<QTextEdit::ExtraSelection>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QTextEdit::ExtraSelection *ritual_list_at_QTextEdit__ExtraSelection(
    const QList<QTextEdit::ExtraSelection> *self,
    long long index) {
  return new QTextEdit::ExtraSelection(self->at(index));
}

//  QList<QTextEdit::ExtraSelection>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTextEdit__ExtraSelection(
    QList<QTextEdit::ExtraSelection> *self) {
  delete self;
}

//  the QMetaType of QList<QTextEdit::ExtraSelection>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTextEdit__ExtraSelection() {
  return new QMetaType(QMetaType::fromType<QList<QTextEdit::ExtraSelection>>());
}

//  the QMetaSequence of QList<QTextEdit::ExtraSelection>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTextEdit__ExtraSelection() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTextEdit::ExtraSelection>>());
}

#endif  // QT_CONFIG(textedit)
#endif  // QT_CONFIG(textedit)
