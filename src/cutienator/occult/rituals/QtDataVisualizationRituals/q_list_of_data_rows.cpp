//  Written by hand on 2026-12-07, whole: the rituals of the rows of
//  QtDataVisualization and of the arrays of their addresses, which no
//  ritual file of a class holds. Qt writes 'QBarDataRow' for
//  'QList<QBarDataItem>' and 'QBarDataArray' for 'QList<QBarDataRow *>',
//  and the same of QSurfaceDataItem. ListExpert writes the rituals of a
//  list only for a list a function of Qt takes or gives as a value, and
//  the functions of this part take a row by its address alone. The
//  cute classes of the four lists are completed by the class files of
//  QBarDataItem and QSurfaceDataItem (since 2026-12-22, by hand, the
//  ledger's P208; by those of their proxies before).
//  A row crosses as a value does, by the address of its C++ list; an
//  array holds the addresses of rows, as 'QList<QAction *>' does of
//  actions, and Qt takes each row of an array handed to a proxy for its
//  own. Added by hand on 2026-12-22 (the ledger's P215): the copies of a
//  row and of the points of a scatter graph, and the look for a row of a
//  proxy, at the end.
#include <QtDataVisualization/qbardataproxy.h>
#include <QtDataVisualization/qbardataitem.h>
#include <QtDataVisualization/qsurfacedataproxy.h>
#include <QtDataVisualization/qsurfacedataitem.h>
#include <QtDataVisualization/qscatterdataproxy.h>
#include <QtCore/qlist.h>

//  QList<QBarDataItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QBarDataItem> *ritual_list_make_QBarDataItem() {
  return new QList<QBarDataItem>();
}

//  void QList<QBarDataItem>::append(const QBarDataItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QBarDataItem(
    QList<QBarDataItem> *self,
    const QBarDataItem *element) {
  self->append(*element);
}

//  qsizetype QList<QBarDataItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QBarDataItem(const QList<QBarDataItem> *self) {
  return self->size();
}

//  const QBarDataItem &QList<QBarDataItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QBarDataItem *ritual_list_at_QBarDataItem(
    const QList<QBarDataItem> *self,
    long long index) {
  return new QBarDataItem(self->at(index));
}

//  QList<QBarDataItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QBarDataItem(QList<QBarDataItem> *self) {
  delete self;
}

//  QList<QBarDataRow *>::QList()
extern "C" Q_DECL_EXPORT
QList<QBarDataRow *> *ritual_list_make_QList_QBarDataItem_ptr() {
  return new QList<QBarDataRow *>();
}

//  void QList<QBarDataRow *>::append(QBarDataRow *const &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QList_QBarDataItem_ptr(
    QList<QBarDataRow *> *self,
    QBarDataRow *element) {
  self->append(element);
}

//  qsizetype QList<QBarDataRow *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QList_QBarDataItem_ptr(
    const QList<QBarDataRow *> *self) {
  return self->size();
}

//  QBarDataRow *const &QList<QBarDataRow *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QBarDataRow *ritual_list_at_QList_QBarDataItem_ptr(
    const QList<QBarDataRow *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QBarDataRow *>::~QList(), which leaves the rows as they are
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QList_QBarDataItem_ptr(QList<QBarDataRow *> *self) {
  delete self;
}

//  the QMetaType of QList<QList<QBarDataItem> *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QList_QBarDataItem_ptr() {
  return new QMetaType(
      QMetaType::fromType<QList<QList<QBarDataItem> *>>());
}

//  the QMetaSequence of QList<QList<QBarDataItem> *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QList_QBarDataItem_ptr() {
  return new QMetaSequence(
      QMetaSequence::fromContainer<QList<QList<QBarDataItem> *>>());
}

//  QList<QSurfaceDataItem>::QList()
extern "C" Q_DECL_EXPORT
QList<QSurfaceDataItem> *ritual_list_make_QSurfaceDataItem() {
  return new QList<QSurfaceDataItem>();
}

//  void QList<QSurfaceDataItem>::append(const QSurfaceDataItem &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSurfaceDataItem(
    QList<QSurfaceDataItem> *self,
    const QSurfaceDataItem *element) {
  self->append(*element);
}

//  qsizetype QList<QSurfaceDataItem>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSurfaceDataItem(
    const QList<QSurfaceDataItem> *self) {
  return self->size();
}

//  const QSurfaceDataItem &QList<QSurfaceDataItem>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSurfaceDataItem *ritual_list_at_QSurfaceDataItem(
    const QList<QSurfaceDataItem> *self,
    long long index) {
  return new QSurfaceDataItem(self->at(index));
}

//  QList<QSurfaceDataItem>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSurfaceDataItem(QList<QSurfaceDataItem> *self) {
  delete self;
}

//  QList<QSurfaceDataRow *>::QList()
extern "C" Q_DECL_EXPORT
QList<QSurfaceDataRow *> *ritual_list_make_QList_QSurfaceDataItem_ptr() {
  return new QList<QSurfaceDataRow *>();
}

//  void QList<QSurfaceDataRow *>::append(QSurfaceDataRow *const &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QList_QSurfaceDataItem_ptr(
    QList<QSurfaceDataRow *> *self,
    QSurfaceDataRow *element) {
  self->append(element);
}

//  qsizetype QList<QSurfaceDataRow *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QList_QSurfaceDataItem_ptr(
    const QList<QSurfaceDataRow *> *self) {
  return self->size();
}

//  QSurfaceDataRow *const &QList<QSurfaceDataRow *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QSurfaceDataRow *ritual_list_at_QList_QSurfaceDataItem_ptr(
    const QList<QSurfaceDataRow *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QSurfaceDataRow *>::~QList(), which leaves the rows as they are
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QList_QSurfaceDataItem_ptr(
    QList<QSurfaceDataRow *> *self) {
  delete self;
}

//  the QMetaType of QList<QList<QSurfaceDataItem> *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QList_QSurfaceDataItem_ptr() {
  return new QMetaType(
      QMetaType::fromType<QList<QList<QSurfaceDataItem> *>>());
}

//  the QMetaSequence of QList<QList<QSurfaceDataItem> *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QList_QSurfaceDataItem_ptr() {
  return new QMetaSequence(
      QMetaSequence::fromContainer<QList<QList<QSurfaceDataItem> *>>());
}

//  A copy of a row of bars, which Python owns: C++ shares the bars until one
//  of the two is changed.
extern "C" Q_DECL_EXPORT
QBarDataRow *ritual_cute_bar_data_row_copy(const QBarDataRow *row) {
  return new QBarDataRow(*row);
}

//  The same of a row of a surface.
extern "C" Q_DECL_EXPORT
QSurfaceDataRow *ritual_cute_surface_data_row_copy(
    const QSurfaceDataRow *row) {
  return new QSurfaceDataRow(*row);
}

//  The same of the points of a scatter graph.
extern "C" Q_DECL_EXPORT
QScatterDataArray *ritual_cute_scatter_data_array_copy(
    const QScatterDataArray *points) {
  return new QScatterDataArray(*points);
}

//  Says whether a row is among those of a proxy that is there: of a
//  QBarDataProxy for 0, of a QSurfaceDataProxy for 1. Only the address of
//  the row is looked at, as Qt may have removed it. The numbers are those of
//  'SoughtUgly.__ways__'.
extern "C" Q_DECL_EXPORT
bool ritual_cute_data_row_is_there(
    const void *proxy, const void *row, int way) {
  if (way == 0) {
    const QBarDataArray *rows =
        static_cast<const QBarDataProxy *>(proxy)->array();
    return rows && rows->contains(
        const_cast<QBarDataRow *>(static_cast<const QBarDataRow *>(row)));
  }
  const QSurfaceDataArray *rows =
      static_cast<const QSurfaceDataProxy *>(proxy)->array();
  return rows && rows->contains(const_cast<QSurfaceDataRow *>(
      static_cast<const QSurfaceDataRow *>(row)));
}
