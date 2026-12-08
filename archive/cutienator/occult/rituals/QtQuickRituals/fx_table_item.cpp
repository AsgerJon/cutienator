//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktableview_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_tableview)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktableview_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A FxTableItem that Python can take functions over in. Every FxTableItem
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(quick_itemview)
typedef qreal (*CuteFxTableItemCall0)(const void *, int *);
#endif  // QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)
typedef qreal (*CuteFxTableItemCall1)(const void *, int *);
#endif  // QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)
typedef qreal (*CuteFxTableItemCall2)(const void *, int *);
#endif  // QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)
typedef qreal (*CuteFxTableItemCall3)(const void *, int *);
#endif  // QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)
typedef bool (*CuteFxTableItemCall4)(const void *, qreal, qreal, int *);
#endif  // QT_CONFIG(quick_itemview)
class CuteFxTableItem : public FxTableItem {
public:
  using FxTableItem::FxTableItem;
  CuteFxTableItem(const FxTableItem & other) : FxTableItem(other) {}
  void *taken[5] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(quick_itemview)
    if (!std::strcmp(key, "_ZNK20QQuickItemViewFxItem8positionEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)
    if (!std::strcmp(key, "_ZNK20QQuickItemViewFxItem11endPositionEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)
    if (!std::strcmp(key, "_ZNK20QQuickItemViewFxItem4sizeEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)
    if (!std::strcmp(key, "_ZNK20QQuickItemViewFxItem11sectionSizeEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)
    if (!std::strcmp(key, "_ZNK20QQuickItemViewFxItem8containsEdd")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_itemview)
    return false;
  }

#if QT_CONFIG(quick_itemview)
  //  qreal FxTableItem::position() const
  qreal position() const override {
    if (taken[0]) {
      int handled = 0;
      CuteFxTableItemCall0 call = reinterpret_cast<CuteFxTableItemCall0>(taken[0]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return FxTableItem::position();
  }
#endif  // QT_CONFIG(quick_itemview)

#if QT_CONFIG(quick_itemview)
  //  qreal FxTableItem::endPosition() const
  qreal endPosition() const override {
    if (taken[1]) {
      int handled = 0;
      CuteFxTableItemCall1 call = reinterpret_cast<CuteFxTableItemCall1>(taken[1]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return FxTableItem::endPosition();
  }
#endif  // QT_CONFIG(quick_itemview)

#if QT_CONFIG(quick_itemview)
  //  qreal FxTableItem::size() const
  qreal size() const override {
    if (taken[2]) {
      int handled = 0;
      CuteFxTableItemCall2 call = reinterpret_cast<CuteFxTableItemCall2>(taken[2]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return FxTableItem::size();
  }
#endif  // QT_CONFIG(quick_itemview)

#if QT_CONFIG(quick_itemview)
  //  qreal FxTableItem::sectionSize() const
  qreal sectionSize() const override {
    if (taken[3]) {
      int handled = 0;
      CuteFxTableItemCall3 call = reinterpret_cast<CuteFxTableItemCall3>(taken[3]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return FxTableItem::sectionSize();
  }
#endif  // QT_CONFIG(quick_itemview)

#if QT_CONFIG(quick_itemview)
  //  bool FxTableItem::contains(qreal a0, qreal a1) const
  bool contains(qreal a0, qreal a1) const override {
    if (taken[4]) {
      int handled = 0;
      CuteFxTableItemCall4 call = reinterpret_cast<CuteFxTableItemCall4>(taken[4]);
      bool given = call(this, a0, a1, &handled);
      if (handled) return given;
    }
    return FxTableItem::contains(a0, a1);
  }
#endif  // QT_CONFIG(quick_itemview)
};

//  FxTableItem::FxTableItem(QQuickItem *item, QQuickTableView *table, bool
//      own)
extern "C" Q_DECL_EXPORT
FxTableItem *ritual_ZN11FxTableItemC1EP10QQuickItemP15QQuickTableViewb(
    QQuickItem *item,
    QQuickTableView *table,
    bool own) {
  return new CuteFxTableItem(item, table, own);
}

//  qreal FxTableItem::position() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11FxTableItem8positionEv(const FxTableItem *self) {
  return self->position();
}

//  qreal FxTableItem::endPosition() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11FxTableItem11endPositionEv(const FxTableItem *self) {
  return self->endPosition();
}

//  qreal FxTableItem::size() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11FxTableItem4sizeEv(const FxTableItem *self) {
  return self->size();
}

//  qreal FxTableItem::sectionSize() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11FxTableItem11sectionSizeEv(const FxTableItem *self) {
  return self->sectionSize();
}

//  bool FxTableItem::contains(qreal a0, qreal a1) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11FxTableItem8containsEdd(
    const FxTableItem *self,
    qreal a0,
    qreal a1) {
  return self->contains(a0, a1);
}

//  FxTableItem::~FxTableItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN11FxTableItemD1Ev(FxTableItem *self) {
  delete self;
}

//  a Python function taken by a CuteFxTableItem, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_FxTableItem(
    FxTableItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteFxTableItem *>(self)->take(key, call);
}

//  qreal FxTableItem::position() const
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZNK11FxTableItem8positionEv(const FxTableItem *self) {
  return self->FxTableItem::position();
}

//  qreal FxTableItem::endPosition() const
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZNK11FxTableItem11endPositionEv(const FxTableItem *self) {
  return self->FxTableItem::endPosition();
}

//  qreal FxTableItem::size() const
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZNK11FxTableItem4sizeEv(const FxTableItem *self) {
  return self->FxTableItem::size();
}

//  qreal FxTableItem::sectionSize() const
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZNK11FxTableItem11sectionSizeEv(const FxTableItem *self) {
  return self->FxTableItem::sectionSize();
}

//  bool FxTableItem::contains(qreal a0, qreal a1) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11FxTableItem8containsEdd(
    const FxTableItem *self,
    qreal a0,
    qreal a1) {
  return self->FxTableItem::contains(a0, a1);
}

#endif  // QT_CONFIG(quick_tableview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_tableview)
#include <QtCore/qpoint.h>

//  FxTableItem::FxTableItem(const FxTableItem &other)
extern "C" Q_DECL_EXPORT
FxTableItem *ritual_ZN11FxTableItemC1ERKS_(const FxTableItem *other) {
  return new CuteFxTableItem(*other);
}

//  reads the data member QPoint FxTableItem::cell
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_11FxTableItem4cell(FxTableItem *self) {
  return &self->cell;
}

//  writes the data member QPoint FxTableItem::cell
extern "C" Q_DECL_EXPORT
void ritual_set_11FxTableItem4cell(FxTableItem *self, const QPoint *value) {
  self->cell = *value;
}

#endif  // QT_CONFIG(quick_tableview)

//  Added by hand on 2026-11-30: the rituals of QHash<int, FxTableItem *>,
//  which the cute class calls; written as the generator writes those of
//  other maps.
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<int, FxTableItem *>: QHash<int, FxTableItem *>()
extern "C" Q_DECL_EXPORT
QHash<int, FxTableItem *> *ritual_map_make_QHash_int_FxTableItem_ptr() {
  return new QHash<int, FxTableItem *>();
}

//  QHash<int, FxTableItem *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_int_FxTableItem_ptr(
    QHash<int, FxTableItem *> *self,
    int key,
    FxTableItem *value) {
  self->insert(key, value);
}

//  QHash<int, FxTableItem *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_int_FxTableItem_ptr(
    const QHash<int, FxTableItem *> *self) {
  return self->size();
}

//  QHash<int, FxTableItem *>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QHash_int_FxTableItem_ptr(
    const QHash<int, FxTableItem *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<int, FxTableItem *>: the value at a place
extern "C" Q_DECL_EXPORT
FxTableItem *ritual_map_value_QHash_int_FxTableItem_ptr(
    const QHash<int, FxTableItem *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<int, FxTableItem *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_int_FxTableItem_ptr(
    const QHash<int, FxTableItem *> *self,
    int key) {
  return self->contains(key);
}

//  QHash<int, FxTableItem *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
FxTableItem *ritual_map_get_QHash_int_FxTableItem_ptr(
    const QHash<int, FxTableItem *> *self,
    int key) {
  return self->value(key);
}

//  QHash<int, FxTableItem *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_int_FxTableItem_ptr(QHash<int, FxTableItem *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_tableview)

//  the QMetaType of FxTableItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_FxTableItem() {
  return new QMetaType(QMetaType::fromType<FxTableItem>());
}

//  the QMetaType of QHash<int, FxTableItem *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_int_FxTableItem_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<int, FxTableItem *>>());
}

//  the QMetaAssociation of QHash<int, FxTableItem *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_int_FxTableItem_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<int, FxTableItem *>>());
}

#endif  // QT_CONFIG(quick_tableview)
