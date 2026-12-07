//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicsanchorlayout_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgraphicsanchorlayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <cstring>

//  A QtGraphicsAnchorLayout::AnchorData that Python can take functions over in. Every QtGraphicsAnchorLayout::AnchorData
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicsview)
typedef void (*CuteQtGraphicsAnchorLayout_AnchorDataCall0)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
class CuteQtGraphicsAnchorLayout_AnchorData : public QtGraphicsAnchorLayout::AnchorData {
public:
  using QtGraphicsAnchorLayout::AnchorData::AnchorData;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN22QtGraphicsAnchorLayout10AnchorData19updateChildrenSizesEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    return false;
  }

#if QT_CONFIG(graphicsview)
  //  void QtGraphicsAnchorLayout::AnchorData::updateChildrenSizes()
  void updateChildrenSizes() override {
    if (taken[0]) {
      int handled = 0;
      CuteQtGraphicsAnchorLayout_AnchorDataCall0 call = reinterpret_cast<CuteQtGraphicsAnchorLayout_AnchorDataCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QtGraphicsAnchorLayout::AnchorData::updateChildrenSizes();
  }
#endif  // QT_CONFIG(graphicsview)
};

//  QtGraphicsAnchorLayout::AnchorData::~AnchorData()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QtGraphicsAnchorLayout10AnchorDataD1Ev(
    QtGraphicsAnchorLayout::AnchorData *self) {
  delete self;
}

//  void QtGraphicsAnchorLayout::AnchorData::updateChildrenSizes()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QtGraphicsAnchorLayout10AnchorData19updateChildrenSizesEv(
    QtGraphicsAnchorLayout::AnchorData *self) {
  self->updateChildrenSizes();
}

#if defined(QT_DEBUG)
//  QString QtGraphicsAnchorLayout::AnchorData::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QtGraphicsAnchorLayout10AnchorData8toStringEv(
    const QtGraphicsAnchorLayout::AnchorData *self) {
  return new QString(self->toString());
}
#endif  // defined(QT_DEBUG)

//  a Python function taken by a CuteQtGraphicsAnchorLayout_AnchorData, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtGraphicsAnchorLayout_AnchorData(
    QtGraphicsAnchorLayout::AnchorData *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtGraphicsAnchorLayout_AnchorData *>(self)->take(key, call);
}

//  void QtGraphicsAnchorLayout::AnchorData::updateChildrenSizes()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QtGraphicsAnchorLayout10AnchorData19updateChildrenSizesEv(
    QtGraphicsAnchorLayout::AnchorData *self) {
  self->QtGraphicsAnchorLayout::AnchorData::updateChildrenSizes();
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtCore/qlist.h>

#if defined(QT_DEBUG)
//  reads the data member QString QtGraphicsAnchorLayout::AnchorData::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QtGraphicsAnchorLayout10AnchorData4name(
    QtGraphicsAnchorLayout::AnchorData *self) {
  return new QString(self->name);
}
#endif  // defined(QT_DEBUG)

#if defined(QT_DEBUG)
//  writes the data member QString QtGraphicsAnchorLayout::AnchorData::name
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout10AnchorData4name(
    QtGraphicsAnchorLayout::AnchorData *self,
    const QString *value) {
  self->name = *value;
}
#endif  // defined(QT_DEBUG)

//  reads the data member AnchorVertex *
//      QtGraphicsAnchorLayout::AnchorData::from
extern "C" Q_DECL_EXPORT
QtGraphicsAnchorLayout::AnchorVertex *ritual_get_22QtGraphicsAnchorLayout10AnchorData4from(
    QtGraphicsAnchorLayout::AnchorData *self) {
  return self->from;
}

//  writes the data member AnchorVertex *
//      QtGraphicsAnchorLayout::AnchorData::from
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout10AnchorData4from(
    QtGraphicsAnchorLayout::AnchorData *self,
    QtGraphicsAnchorLayout::AnchorVertex *value) {
  self->from = value;
}

//  reads the data member AnchorVertex *
//      QtGraphicsAnchorLayout::AnchorData::to
extern "C" Q_DECL_EXPORT
QtGraphicsAnchorLayout::AnchorVertex *ritual_get_22QtGraphicsAnchorLayout10AnchorData2to(
    QtGraphicsAnchorLayout::AnchorData *self) {
  return self->to;
}

//  writes the data member AnchorVertex *
//      QtGraphicsAnchorLayout::AnchorData::to
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout10AnchorData2to(
    QtGraphicsAnchorLayout::AnchorData *self,
    QtGraphicsAnchorLayout::AnchorVertex *value) {
  self->to = value;
}

//  reads the data member qreal QtGraphicsAnchorLayout::AnchorData::minSize
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QtGraphicsAnchorLayout10AnchorData7minSize(
    QtGraphicsAnchorLayout::AnchorData *self) {
  return self->minSize;
}

//  writes the data member qreal QtGraphicsAnchorLayout::AnchorData::minSize
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout10AnchorData7minSize(
    QtGraphicsAnchorLayout::AnchorData *self,
    qreal value) {
  self->minSize = value;
}

//  reads the data member qreal QtGraphicsAnchorLayout::AnchorData::prefSize
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QtGraphicsAnchorLayout10AnchorData8prefSize(
    QtGraphicsAnchorLayout::AnchorData *self) {
  return self->prefSize;
}

//  writes the data member qreal QtGraphicsAnchorLayout::AnchorData::prefSize
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout10AnchorData8prefSize(
    QtGraphicsAnchorLayout::AnchorData *self,
    qreal value) {
  self->prefSize = value;
}

//  reads the data member qreal QtGraphicsAnchorLayout::AnchorData::maxSize
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QtGraphicsAnchorLayout10AnchorData7maxSize(
    QtGraphicsAnchorLayout::AnchorData *self) {
  return self->maxSize;
}

//  writes the data member qreal QtGraphicsAnchorLayout::AnchorData::maxSize
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout10AnchorData7maxSize(
    QtGraphicsAnchorLayout::AnchorData *self,
    qreal value) {
  self->maxSize = value;
}

//  reads the data member qreal
//      QtGraphicsAnchorLayout::AnchorData::minPrefSize
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QtGraphicsAnchorLayout10AnchorData11minPrefSize(
    QtGraphicsAnchorLayout::AnchorData *self) {
  return self->minPrefSize;
}

//  writes the data member qreal
//      QtGraphicsAnchorLayout::AnchorData::minPrefSize
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout10AnchorData11minPrefSize(
    QtGraphicsAnchorLayout::AnchorData *self,
    qreal value) {
  self->minPrefSize = value;
}

//  reads the data member qreal
//      QtGraphicsAnchorLayout::AnchorData::maxPrefSize
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QtGraphicsAnchorLayout10AnchorData11maxPrefSize(
    QtGraphicsAnchorLayout::AnchorData *self) {
  return self->maxPrefSize;
}

//  writes the data member qreal
//      QtGraphicsAnchorLayout::AnchorData::maxPrefSize
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout10AnchorData11maxPrefSize(
    QtGraphicsAnchorLayout::AnchorData *self,
    qreal value) {
  self->maxPrefSize = value;
}

//  reads the data member qreal
//      QtGraphicsAnchorLayout::AnchorData::sizeAtMinimum
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QtGraphicsAnchorLayout10AnchorData13sizeAtMinimum(
    QtGraphicsAnchorLayout::AnchorData *self) {
  return self->sizeAtMinimum;
}

//  writes the data member qreal
//      QtGraphicsAnchorLayout::AnchorData::sizeAtMinimum
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout10AnchorData13sizeAtMinimum(
    QtGraphicsAnchorLayout::AnchorData *self,
    qreal value) {
  self->sizeAtMinimum = value;
}

//  reads the data member qreal
//      QtGraphicsAnchorLayout::AnchorData::sizeAtPreferred
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QtGraphicsAnchorLayout10AnchorData15sizeAtPreferred(
    QtGraphicsAnchorLayout::AnchorData *self) {
  return self->sizeAtPreferred;
}

//  writes the data member qreal
//      QtGraphicsAnchorLayout::AnchorData::sizeAtPreferred
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout10AnchorData15sizeAtPreferred(
    QtGraphicsAnchorLayout::AnchorData *self,
    qreal value) {
  self->sizeAtPreferred = value;
}

//  reads the data member qreal
//      QtGraphicsAnchorLayout::AnchorData::sizeAtMaximum
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QtGraphicsAnchorLayout10AnchorData13sizeAtMaximum(
    QtGraphicsAnchorLayout::AnchorData *self) {
  return self->sizeAtMaximum;
}

//  writes the data member qreal
//      QtGraphicsAnchorLayout::AnchorData::sizeAtMaximum
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout10AnchorData13sizeAtMaximum(
    QtGraphicsAnchorLayout::AnchorData *self,
    qreal value) {
  self->sizeAtMaximum = value;
}

//  reads the data member QGraphicsLayoutItem *
//      QtGraphicsAnchorLayout::AnchorData::item
extern "C" Q_DECL_EXPORT
QGraphicsLayoutItem *ritual_get_22QtGraphicsAnchorLayout10AnchorData4item(
    QtGraphicsAnchorLayout::AnchorData *self) {
  return self->item;
}

//  writes the data member QGraphicsLayoutItem *
//      QtGraphicsAnchorLayout::AnchorData::item
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout10AnchorData4item(
    QtGraphicsAnchorLayout::AnchorData *self,
    QGraphicsLayoutItem *value) {
  self->item = value;
}

//  reads the data member QGraphicsAnchor *
//      QtGraphicsAnchorLayout::AnchorData::graphicsAnchor
extern "C" Q_DECL_EXPORT
QGraphicsAnchor *ritual_get_22QtGraphicsAnchorLayout10AnchorData14graphicsAnchor(
    QtGraphicsAnchorLayout::AnchorData *self) {
  return self->graphicsAnchor;
}

//  writes the data member QGraphicsAnchor *
//      QtGraphicsAnchorLayout::AnchorData::graphicsAnchor
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout10AnchorData14graphicsAnchor(
    QtGraphicsAnchorLayout::AnchorData *self,
    QGraphicsAnchor *value) {
  self->graphicsAnchor = value;
}

//  reads the data member uint QtGraphicsAnchorLayout::AnchorData::type
extern "C" Q_DECL_EXPORT
uint ritual_get_22QtGraphicsAnchorLayout10AnchorData4type(
    QtGraphicsAnchorLayout::AnchorData *self) {
  return self->type;
}

//  writes the data member uint QtGraphicsAnchorLayout::AnchorData::type
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout10AnchorData4type(
    QtGraphicsAnchorLayout::AnchorData *self,
    uint value) {
  self->type = value;
}

//  reads the data member uint
//      QtGraphicsAnchorLayout::AnchorData::isLayoutAnchor
extern "C" Q_DECL_EXPORT
uint ritual_get_22QtGraphicsAnchorLayout10AnchorData14isLayoutAnchor(
    QtGraphicsAnchorLayout::AnchorData *self) {
  return self->isLayoutAnchor;
}

//  writes the data member uint
//      QtGraphicsAnchorLayout::AnchorData::isLayoutAnchor
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout10AnchorData14isLayoutAnchor(
    QtGraphicsAnchorLayout::AnchorData *self,
    uint value) {
  self->isLayoutAnchor = value;
}

//  reads the data member uint
//      QtGraphicsAnchorLayout::AnchorData::isCenterAnchor
extern "C" Q_DECL_EXPORT
uint ritual_get_22QtGraphicsAnchorLayout10AnchorData14isCenterAnchor(
    QtGraphicsAnchorLayout::AnchorData *self) {
  return self->isCenterAnchor;
}

//  writes the data member uint
//      QtGraphicsAnchorLayout::AnchorData::isCenterAnchor
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout10AnchorData14isCenterAnchor(
    QtGraphicsAnchorLayout::AnchorData *self,
    uint value) {
  self->isCenterAnchor = value;
}

//  reads the data member uint QtGraphicsAnchorLayout::AnchorData::isVertical
extern "C" Q_DECL_EXPORT
uint ritual_get_22QtGraphicsAnchorLayout10AnchorData10isVertical(
    QtGraphicsAnchorLayout::AnchorData *self) {
  return self->isVertical;
}

//  writes the data member uint
//      QtGraphicsAnchorLayout::AnchorData::isVertical
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout10AnchorData10isVertical(
    QtGraphicsAnchorLayout::AnchorData *self,
    uint value) {
  self->isVertical = value;
}

//  reads the data member uint QtGraphicsAnchorLayout::AnchorData::dependency
extern "C" Q_DECL_EXPORT
uint ritual_get_22QtGraphicsAnchorLayout10AnchorData10dependency(
    QtGraphicsAnchorLayout::AnchorData *self) {
  return self->dependency;
}

//  writes the data member uint
//      QtGraphicsAnchorLayout::AnchorData::dependency
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout10AnchorData10dependency(
    QtGraphicsAnchorLayout::AnchorData *self,
    uint value) {
  self->dependency = value;
}

//  QList<QtGraphicsAnchorLayout::AnchorData *>::QList()
extern "C" Q_DECL_EXPORT
QList<QtGraphicsAnchorLayout::AnchorData *> *ritual_list_make_QtGraphicsAnchorLayout__AnchorData_ptr() {
  return new QList<QtGraphicsAnchorLayout::AnchorData *>();
}

//  void QList<QtGraphicsAnchorLayout::AnchorData *>::append(const
//      QtGraphicsAnchorLayout::AnchorData * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QtGraphicsAnchorLayout__AnchorData_ptr(
    QList<QtGraphicsAnchorLayout::AnchorData *> *self,
    QtGraphicsAnchorLayout::AnchorData *element) {
  self->append(element);
}

//  qsizetype QList<QtGraphicsAnchorLayout::AnchorData *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QtGraphicsAnchorLayout__AnchorData_ptr(
    const QList<QtGraphicsAnchorLayout::AnchorData *> *self) {
  return self->size();
}

//  const QtGraphicsAnchorLayout::AnchorData *
//      &QList<QtGraphicsAnchorLayout::AnchorData *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QtGraphicsAnchorLayout::AnchorData *ritual_list_at_QtGraphicsAnchorLayout__AnchorData_ptr(
    const QList<QtGraphicsAnchorLayout::AnchorData *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QtGraphicsAnchorLayout::AnchorData *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QtGraphicsAnchorLayout__AnchorData_ptr(
    QList<QtGraphicsAnchorLayout::AnchorData *> *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  QSet<QtGraphicsAnchorLayout::AnchorData *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QtGraphicsAnchorLayout::AnchorData *> *ritual_qset_make_QtGraphicsAnchorLayout__AnchorData_ptr() {
  return new QSet<QtGraphicsAnchorLayout::AnchorData *>();
}

//  void QSet<QtGraphicsAnchorLayout::AnchorData *>::insert(const
//      QtGraphicsAnchorLayout::AnchorData * &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QtGraphicsAnchorLayout__AnchorData_ptr(
    QSet<QtGraphicsAnchorLayout::AnchorData *> *self,
    QtGraphicsAnchorLayout::AnchorData *element) {
  self->insert(element);
}

//  qsizetype QSet<QtGraphicsAnchorLayout::AnchorData *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QtGraphicsAnchorLayout__AnchorData_ptr(
    const QSet<QtGraphicsAnchorLayout::AnchorData *> *self) {
  return self->size();
}

//  const QtGraphicsAnchorLayout::AnchorData *
//      &QSet<QtGraphicsAnchorLayout::AnchorData
//      *>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QtGraphicsAnchorLayout::AnchorData *ritual_qset_at_QtGraphicsAnchorLayout__AnchorData_ptr(
    const QSet<QtGraphicsAnchorLayout::AnchorData *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QtGraphicsAnchorLayout::AnchorData *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QtGraphicsAnchorLayout__AnchorData_ptr(
    QSet<QtGraphicsAnchorLayout::AnchorData *> *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  the QMetaType of QSet<QtGraphicsAnchorLayout::AnchorData *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QtGraphicsAnchorLayout__AnchorData_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QtGraphicsAnchorLayout::AnchorData *>>());
}

//  the QMetaSequence of QSet<QtGraphicsAnchorLayout::AnchorData *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QtGraphicsAnchorLayout__AnchorData_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QtGraphicsAnchorLayout::AnchorData *>>());
}

//  the QMetaType of QList<QtGraphicsAnchorLayout::AnchorData *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QtGraphicsAnchorLayout__AnchorData_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QtGraphicsAnchorLayout::AnchorData *>>());
}

//  the QMetaSequence of QList<QtGraphicsAnchorLayout::AnchorData *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QtGraphicsAnchorLayout__AnchorData_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QtGraphicsAnchorLayout::AnchorData *>>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
