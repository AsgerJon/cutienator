//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qfiledialog_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(filedialog)
#if QT_CONFIG(filedialog)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qfiledialog_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QFileDialogPrivate::HistoryItem::~HistoryItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFileDialogPrivate11HistoryItemD1Ev(
    QFileDialogPrivate::HistoryItem *self) {
  delete self;
}

#endif  // QT_CONFIG(filedialog)
#endif  // QT_CONFIG(filedialog)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(filedialog)
#if QT_CONFIG(filedialog)
#include <QtCore/qstring.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qlist.h>

//  QFileDialogPrivate::HistoryItem::HistoryItem()
extern "C" Q_DECL_EXPORT
QFileDialogPrivate::HistoryItem *ritual_ZN18QFileDialogPrivate11HistoryItemC1Ev() {
  return new QFileDialogPrivate::HistoryItem();
}

//  QFileDialogPrivate::HistoryItem::HistoryItem(const
//      QFileDialogPrivate::HistoryItem &other)
extern "C" Q_DECL_EXPORT
QFileDialogPrivate::HistoryItem *ritual_ZN18QFileDialogPrivate11HistoryItemC1ERKS0_(
    const QFileDialogPrivate::HistoryItem *other) {
  return new QFileDialogPrivate::HistoryItem(*other);
}

//  reads the data member QString QFileDialogPrivate::HistoryItem::path
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QFileDialogPrivate11HistoryItem4path(
    QFileDialogPrivate::HistoryItem *self) {
  return new QString(self->path);
}

//  writes the data member QString QFileDialogPrivate::HistoryItem::path
extern "C" Q_DECL_EXPORT
void ritual_set_18QFileDialogPrivate11HistoryItem4path(
    QFileDialogPrivate::HistoryItem *self,
    const QString *value) {
  self->path = *value;
}

//  reads the data member PersistentModelIndexList
//      QFileDialogPrivate::HistoryItem::selection
extern "C" Q_DECL_EXPORT
QList<QPersistentModelIndex> *ritual_get_18QFileDialogPrivate11HistoryItem9selection(
    QFileDialogPrivate::HistoryItem *self) {
  return &self->selection;
}

//  writes the data member PersistentModelIndexList
//      QFileDialogPrivate::HistoryItem::selection
extern "C" Q_DECL_EXPORT
void ritual_set_18QFileDialogPrivate11HistoryItem9selection(
    QFileDialogPrivate::HistoryItem *self,
    const QList<QPersistentModelIndex> *value) {
  self->selection = *value;
}

//  QList<QFileDialogPrivate::HistoryItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QFileDialogPrivate::HistoryItem> *ritual_list_make_QFileDialogPrivate__HistoryItem() {
  return new QList<QFileDialogPrivate::HistoryItem>();
}

//  void QList<QFileDialogPrivate::HistoryItem>::append(const
//      QFileDialogPrivate::HistoryItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QFileDialogPrivate__HistoryItem(
    QList<QFileDialogPrivate::HistoryItem> *self,
    const QFileDialogPrivate::HistoryItem *element) {
  self->append(*element);
}

//  qsizetype QList<QFileDialogPrivate::HistoryItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QFileDialogPrivate__HistoryItem(
    const QList<QFileDialogPrivate::HistoryItem> *self) {
  return self->size();
}

//  const QFileDialogPrivate::HistoryItem
//      &QList<QFileDialogPrivate::HistoryItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QFileDialogPrivate::HistoryItem *ritual_list_at_QFileDialogPrivate__HistoryItem(
    const QList<QFileDialogPrivate::HistoryItem> *self,
    long long index) {
  return new QFileDialogPrivate::HistoryItem(self->at(index));
}

//  QList<QFileDialogPrivate::HistoryItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QFileDialogPrivate__HistoryItem(
    QList<QFileDialogPrivate::HistoryItem> *self) {
  delete self;
}

#endif  // QT_CONFIG(filedialog)
#endif  // QT_CONFIG(filedialog)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(filedialog)
#if QT_CONFIG(filedialog)

//  the QMetaType of QFileDialogPrivate::HistoryItem, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFileDialogPrivate_HistoryItem() {
  return new QMetaType(QMetaType::fromType<QFileDialogPrivate::HistoryItem>());
}

//  the QMetaType of QList<QFileDialogPrivate::HistoryItem>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QFileDialogPrivate__HistoryItem() {
  return new QMetaType(QMetaType::fromType<QList<QFileDialogPrivate::HistoryItem>>());
}

//  the QMetaSequence of QList<QFileDialogPrivate::HistoryItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QFileDialogPrivate__HistoryItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QFileDialogPrivate::HistoryItem>>());
}

#endif  // QT_CONFIG(filedialog)
#endif  // QT_CONFIG(filedialog)
