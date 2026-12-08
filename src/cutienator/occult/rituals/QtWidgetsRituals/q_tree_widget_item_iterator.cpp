//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qtreewidgetitemiterator.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(treewidget)
#if QT_CONFIG(treewidget)
#include <QtWidgets/qtreewidgetitemiterator.h>

//  QTreeWidgetItemIterator::QTreeWidgetItemIterator(const
//      QTreeWidgetItemIterator &it)
extern "C" Q_DECL_EXPORT
QTreeWidgetItemIterator *ritual_ZN23QTreeWidgetItemIteratorC1ERKS_(
    const QTreeWidgetItemIterator *it) {
  return new QTreeWidgetItemIterator(*it);
}

//  QTreeWidgetItemIterator::QTreeWidgetItemIterator(QTreeWidget *widget,
//      IteratorFlags flags)
extern "C" Q_DECL_EXPORT
QTreeWidgetItemIterator *ritual_ZN23QTreeWidgetItemIteratorC1EP11QTreeWidget6QFlagsINS_12IteratorFlagEE(
    QTreeWidget *widget,
    int flags) {
  return new QTreeWidgetItemIterator(
      widget,
      QFlags<QTreeWidgetItemIterator::IteratorFlag>::fromInt(flags));
}

//  QTreeWidgetItemIterator::QTreeWidgetItemIterator(QTreeWidgetItem *item,
//      IteratorFlags flags)
extern "C" Q_DECL_EXPORT
QTreeWidgetItemIterator *ritual_ZN23QTreeWidgetItemIteratorC1EP15QTreeWidgetItem6QFlagsINS_12IteratorFlagEE(
    QTreeWidgetItem *item,
    int flags) {
  return new QTreeWidgetItemIterator(
      item,
      QFlags<QTreeWidgetItemIterator::IteratorFlag>::fromInt(flags));
}

//  QTreeWidgetItemIterator::~QTreeWidgetItemIterator()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QTreeWidgetItemIteratorD1Ev(QTreeWidgetItemIterator *self) {
  delete self;
}

//  QTreeWidgetItemIterator &QTreeWidgetItemIterator::operator=(const
//      QTreeWidgetItemIterator &it)
extern "C" Q_DECL_EXPORT
QTreeWidgetItemIterator *ritual_ZN23QTreeWidgetItemIteratoraSERKS_(
    QTreeWidgetItemIterator *self,
    const QTreeWidgetItemIterator *it) {
  return &(self->operator=(*it));
}

//  QTreeWidgetItemIterator &QTreeWidgetItemIterator::operator++()
extern "C" Q_DECL_EXPORT
QTreeWidgetItemIterator *ritual_ZN23QTreeWidgetItemIteratorppEv(
    QTreeWidgetItemIterator *self) {
  return &(self->operator++());
}

//  const QTreeWidgetItemIterator QTreeWidgetItemIterator::operator++(int a0)
extern "C" Q_DECL_EXPORT
QTreeWidgetItemIterator *ritual_ZN23QTreeWidgetItemIteratorppEi(
    QTreeWidgetItemIterator *self,
    int a0) {
  return new QTreeWidgetItemIterator(self->operator++(a0));
}

//  QTreeWidgetItemIterator &QTreeWidgetItemIterator::operator+=(int n)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QTreeWidgetItemIteratorpLEi(
    QTreeWidgetItemIterator *self,
    int n) {
  self->operator+=(n);
}

//  QTreeWidgetItemIterator &QTreeWidgetItemIterator::operator--()
extern "C" Q_DECL_EXPORT
QTreeWidgetItemIterator *ritual_ZN23QTreeWidgetItemIteratormmEv(
    QTreeWidgetItemIterator *self) {
  return &(self->operator--());
}

//  const QTreeWidgetItemIterator QTreeWidgetItemIterator::operator--(int a0)
extern "C" Q_DECL_EXPORT
QTreeWidgetItemIterator *ritual_ZN23QTreeWidgetItemIteratormmEi(
    QTreeWidgetItemIterator *self,
    int a0) {
  return new QTreeWidgetItemIterator(self->operator--(a0));
}

//  QTreeWidgetItemIterator &QTreeWidgetItemIterator::operator-=(int n)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QTreeWidgetItemIteratormIEi(
    QTreeWidgetItemIterator *self,
    int n) {
  self->operator-=(n);
}

//  QTreeWidgetItem *QTreeWidgetItemIterator::operator*() const
extern "C" Q_DECL_EXPORT
QTreeWidgetItem *ritual_ZNK23QTreeWidgetItemIteratordeEv(
    const QTreeWidgetItemIterator *self) {
  return self->operator*();
}




#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(treewidget)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(treewidget)
#if QT_CONFIG(treewidget)
#include <QtCore/qlist.h>





//  QList<QTreeWidgetItemIterator *>::QList()
extern "C" Q_DECL_EXPORT
QList<QTreeWidgetItemIterator *> *ritual_list_make_QTreeWidgetItemIterator_ptr() {
  return new QList<QTreeWidgetItemIterator *>();
}

//  void QList<QTreeWidgetItemIterator *>::append(const
//      QTreeWidgetItemIterator * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTreeWidgetItemIterator_ptr(
    QList<QTreeWidgetItemIterator *> *self,
    QTreeWidgetItemIterator *element) {
  self->append(element);
}

//  qsizetype QList<QTreeWidgetItemIterator *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTreeWidgetItemIterator_ptr(
    const QList<QTreeWidgetItemIterator *> *self) {
  return self->size();
}

//  const QTreeWidgetItemIterator * &QList<QTreeWidgetItemIterator
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QTreeWidgetItemIterator *ritual_list_at_QTreeWidgetItemIterator_ptr(
    const QList<QTreeWidgetItemIterator *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QTreeWidgetItemIterator *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTreeWidgetItemIterator_ptr(
    QList<QTreeWidgetItemIterator *> *self) {
  delete self;
}

#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(treewidget)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(treewidget)
#if QT_CONFIG(treewidget)

//  the QMetaType of QTreeWidgetItemIterator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTreeWidgetItemIterator() {
  return new QMetaType(QMetaType::fromType<QTreeWidgetItemIterator>());
}

//  the QMetaType of QList<QTreeWidgetItemIterator *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTreeWidgetItemIterator_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QTreeWidgetItemIterator *>>());
}

//  the QMetaSequence of QList<QTreeWidgetItemIterator *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTreeWidgetItemIterator_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTreeWidgetItemIterator *>>());
}

#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(treewidget)
