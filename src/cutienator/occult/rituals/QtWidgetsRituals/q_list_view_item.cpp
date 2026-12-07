//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qlistview_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(listview)
#if QT_CONFIG(listview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qlistview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtCore/qpoint.h>

//  QListViewItem::QListViewItem()
extern "C" Q_DECL_EXPORT
QListViewItem *ritual_ZN13QListViewItemC1Ev() {
  return new QListViewItem();
}

//  QListViewItem::QListViewItem(QRect r, int i)
extern "C" Q_DECL_EXPORT
QListViewItem *ritual_ZN13QListViewItemC1E5QRecti(const QRect *r, int i) {
  return new QListViewItem(*r, i);
}

//  bool QListViewItem::operator==(const QListViewItem &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QListViewItemeqERKS_(
    const QListViewItem *self,
    const QListViewItem *other) {
  return self->operator==(*other);
}

//  bool QListViewItem::operator!=(const QListViewItem &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QListViewItemneERKS_(
    const QListViewItem *self,
    const QListViewItem *other) {
  return self->operator!=(*other);
}

//  bool QListViewItem::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QListViewItem7isValidEv(const QListViewItem *self) {
  return self->isValid();
}

//  void QListViewItem::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QListViewItem10invalidateEv(QListViewItem *self) {
  self->invalidate();
}

//  void QListViewItem::resize(QSize size)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QListViewItem6resizeE5QSize(
    QListViewItem *self,
    const QSize *size) {
  self->resize(*size);
}

//  void QListViewItem::move(QPoint position)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QListViewItem4moveE6QPoint(
    QListViewItem *self,
    const QPoint *position) {
  self->move(*position);
}

//  int QListViewItem::width() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QListViewItem5widthEv(const QListViewItem *self) {
  return self->width();
}

//  int QListViewItem::height() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QListViewItem6heightEv(const QListViewItem *self) {
  return self->height();
}

//  QRect QListViewItem::rect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK13QListViewItem4rectEv(const QListViewItem *self) {
  return new QRect(self->rect());
}

//  QListViewItem::~QListViewItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QListViewItemD1Ev(QListViewItem *self) {
  delete self;
}

#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(listview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(listview)
#if QT_CONFIG(listview)
#include <QtCore/qlist.h>

//  QListViewItem::QListViewItem(const QListViewItem &other)
extern "C" Q_DECL_EXPORT
QListViewItem *ritual_ZN13QListViewItemC1ERKS_(const QListViewItem *other) {
  return new QListViewItem(*other);
}

//  reads the data member int QListViewItem::x
extern "C" Q_DECL_EXPORT
int ritual_get_13QListViewItem1x(QListViewItem *self) {
  return self->x;
}

//  writes the data member int QListViewItem::x
extern "C" Q_DECL_EXPORT
void ritual_set_13QListViewItem1x(QListViewItem *self, int value) {
  self->x = value;
}

//  reads the data member int QListViewItem::y
extern "C" Q_DECL_EXPORT
int ritual_get_13QListViewItem1y(QListViewItem *self) {
  return self->y;
}

//  writes the data member int QListViewItem::y
extern "C" Q_DECL_EXPORT
void ritual_set_13QListViewItem1y(QListViewItem *self, int value) {
  self->y = value;
}

//  reads the data member short QListViewItem::w
extern "C" Q_DECL_EXPORT
short ritual_get_13QListViewItem1w(QListViewItem *self) {
  return self->w;
}

//  writes the data member short QListViewItem::w
extern "C" Q_DECL_EXPORT
void ritual_set_13QListViewItem1w(QListViewItem *self, short value) {
  self->w = value;
}

//  reads the data member short QListViewItem::h
extern "C" Q_DECL_EXPORT
short ritual_get_13QListViewItem1h(QListViewItem *self) {
  return self->h;
}

//  writes the data member short QListViewItem::h
extern "C" Q_DECL_EXPORT
void ritual_set_13QListViewItem1h(QListViewItem *self, short value) {
  self->h = value;
}

//  reads the data member int QListViewItem::indexHint
extern "C" Q_DECL_EXPORT
int ritual_get_13QListViewItem9indexHint(QListViewItem *self) {
  return self->indexHint;
}

//  writes the data member int QListViewItem::indexHint
extern "C" Q_DECL_EXPORT
void ritual_set_13QListViewItem9indexHint(QListViewItem *self, int value) {
  self->indexHint = value;
}

//  reads the data member uint QListViewItem::visited
extern "C" Q_DECL_EXPORT
uint ritual_get_13QListViewItem7visited(QListViewItem *self) {
  return self->visited;
}

//  writes the data member uint QListViewItem::visited
extern "C" Q_DECL_EXPORT
void ritual_set_13QListViewItem7visited(QListViewItem *self, uint value) {
  self->visited = value;
}

//  QList<QListViewItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QListViewItem> *ritual_list_make_QListViewItem() {
  return new QList<QListViewItem>();
}

//  void QList<QListViewItem>::append(const QListViewItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QListViewItem(
    QList<QListViewItem> *self,
    const QListViewItem *element) {
  self->append(*element);
}

//  qsizetype QList<QListViewItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QListViewItem(const QList<QListViewItem> *self) {
  return self->size();
}

//  const QListViewItem &QList<QListViewItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QListViewItem *ritual_list_at_QListViewItem(
    const QList<QListViewItem> *self,
    long long index) {
  return new QListViewItem(self->at(index));
}

//  QList<QListViewItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QListViewItem(QList<QListViewItem> *self) {
  delete self;
}

#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(listview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(listview)
#if QT_CONFIG(listview)

//  the QMetaType of QListViewItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QListViewItem() {
  return new QMetaType(QMetaType::fromType<QListViewItem>());
}

//  the QMetaType of QList<QListViewItem>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QListViewItem() {
  return new QMetaType(QMetaType::fromType<QList<QListViewItem>>());
}

//  the QMetaSequence of QList<QListViewItem>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QListViewItem() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QListViewItem>>());
}

#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(listview)
