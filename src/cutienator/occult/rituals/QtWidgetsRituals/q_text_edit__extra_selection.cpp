//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qtextedit.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(textedit)
#if QT_CONFIG(textedit)
#include <QtWidgets/qtextedit.h>

//  QTextEdit::ExtraSelection::~ExtraSelection()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTextEdit14ExtraSelectionD1Ev(
    QTextEdit::ExtraSelection *self) {
  delete self;
}

#endif  // QT_CONFIG(textedit)
#endif  // QT_CONFIG(textedit)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(textedit)
#if QT_CONFIG(textedit)
#include <QtGui/qtextcursor.h>
#include <QtGui/qtextformat.h>
#include <QtCore/qlist.h>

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

#endif  // QT_CONFIG(textedit)
#endif  // QT_CONFIG(textedit)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(textedit)
#if QT_CONFIG(textedit)

//  the QMetaType of QTextEdit::ExtraSelection, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextEdit_ExtraSelection() {
  return new QMetaType(QMetaType::fromType<QTextEdit::ExtraSelection>());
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
