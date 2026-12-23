//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qitemeditorfactory.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#include <QtWidgets/qitemeditorfactory.h>
#include <QtCore/qbytearray.h>
#include <cstring>

//  A QItemEditorCreatorBase that Python can take functions over in. Every QItemEditorCreatorBase
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemviews)
typedef void * (*CuteQItemEditorCreatorBaseCall0)(const void *, QWidget *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef const QByteArray * (*CuteQItemEditorCreatorBaseCall1)(const void *, int *);
#endif  // QT_CONFIG(itemviews)
//  By hand on 2026-12-23 (the ledger's P223); see cute_ends.cpp.
void cuteEndOfQtWidgets(const void *object);
class CuteQItemEditorCreatorBase : public QItemEditorCreatorBase {
public:
  using QItemEditorCreatorBase::QItemEditorCreatorBase;
  void *taken[2] = {};
  //  By hand on 2026-12-23 (the ledger's P223): Qt tells of its end.
  ~CuteQItemEditorCreatorBase() override { cuteEndOfQtWidgets(this); }

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK22QItemEditorCreatorBase12createWidgetEP7QWidget")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK22QItemEditorCreatorBase17valuePropertyNameEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
    return false;
  }

#if QT_CONFIG(itemviews)
  //  QWidget *QItemEditorCreatorBase::createWidget(QWidget *parent) const
  QWidget *createWidget(QWidget *parent) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQItemEditorCreatorBaseCall0 call = reinterpret_cast<CuteQItemEditorCreatorBaseCall0>(taken[0]);
      void * given = call(this, parent, &handled);
      if (handled) return static_cast<QWidget *>(given);
    }
    return {};
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  QByteArray QItemEditorCreatorBase::valuePropertyName() const
  QByteArray valuePropertyName() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQItemEditorCreatorBaseCall1 call = reinterpret_cast<CuteQItemEditorCreatorBaseCall1>(taken[1]);
      const QByteArray * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return {};
  }
#endif  // QT_CONFIG(itemviews)
};

//  QItemEditorCreatorBase::~QItemEditorCreatorBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QItemEditorCreatorBaseD1Ev(QItemEditorCreatorBase *self) {
  delete self;
}

//  QWidget *QItemEditorCreatorBase::createWidget(QWidget *parent) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK22QItemEditorCreatorBase12createWidgetEP7QWidget(
    const QItemEditorCreatorBase *self,
    QWidget *parent) {
  return self->createWidget(parent);
}

//  QByteArray QItemEditorCreatorBase::valuePropertyName() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK22QItemEditorCreatorBase17valuePropertyNameEv(
    const QItemEditorCreatorBase *self) {
  return new QByteArray(self->valuePropertyName());
}

//  a Python function taken by a CuteQItemEditorCreatorBase, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QItemEditorCreatorBase(
    QItemEditorCreatorBase *self,
    const char *key,
    void *call) {
  return static_cast<CuteQItemEditorCreatorBase *>(self)->take(key, call);
}

#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(itemviews)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)

//  QItemEditorCreatorBase::QItemEditorCreatorBase()
extern "C" Q_DECL_EXPORT
QItemEditorCreatorBase *ritual_ZN22QItemEditorCreatorBaseC1Ev() {
  return new CuteQItemEditorCreatorBase();
}

#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(itemviews)

//  Added by hand on 2026-11-30: the rituals of QHash<int,
//  QItemEditorCreatorBase *>, which the cute class calls; written as the
//  generator writes those of other maps.
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<int, QItemEditorCreatorBase *>: QHash<int, QItemEditorCreatorBase *>()
extern "C" Q_DECL_EXPORT
QHash<int, QItemEditorCreatorBase *> *ritual_map_make_QHash_int_QItemEditorCreatorBase_ptr() {
  return new QHash<int, QItemEditorCreatorBase *>();
}

//  QHash<int, QItemEditorCreatorBase *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_int_QItemEditorCreatorBase_ptr(
    QHash<int, QItemEditorCreatorBase *> *self,
    int key,
    QItemEditorCreatorBase *value) {
  self->insert(key, value);
}

//  QHash<int, QItemEditorCreatorBase *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_int_QItemEditorCreatorBase_ptr(
    const QHash<int, QItemEditorCreatorBase *> *self) {
  return self->size();
}

//  QHash<int, QItemEditorCreatorBase *>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QHash_int_QItemEditorCreatorBase_ptr(
    const QHash<int, QItemEditorCreatorBase *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<int, QItemEditorCreatorBase *>: the value at a place
extern "C" Q_DECL_EXPORT
QItemEditorCreatorBase *ritual_map_value_QHash_int_QItemEditorCreatorBase_ptr(
    const QHash<int, QItemEditorCreatorBase *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<int, QItemEditorCreatorBase *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_int_QItemEditorCreatorBase_ptr(
    const QHash<int, QItemEditorCreatorBase *> *self,
    int key) {
  return self->contains(key);
}

//  QHash<int, QItemEditorCreatorBase *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QItemEditorCreatorBase *ritual_map_get_QHash_int_QItemEditorCreatorBase_ptr(
    const QHash<int, QItemEditorCreatorBase *> *self,
    int key) {
  return self->value(key);
}

//  QHash<int, QItemEditorCreatorBase *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_int_QItemEditorCreatorBase_ptr(QHash<int, QItemEditorCreatorBase *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)

//  the QMetaType of QItemEditorCreatorBase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QItemEditorCreatorBase() {
  return new QMetaType(QMetaType::fromType<QItemEditorCreatorBase>());
}

//  the QMetaType of QHash<int, QItemEditorCreatorBase *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_int_QItemEditorCreatorBase_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<int, QItemEditorCreatorBase *>>());
}

//  the QMetaAssociation of QHash<int, QItemEditorCreatorBase *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_int_QItemEditorCreatorBase_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<int, QItemEditorCreatorBase *>>());
}

#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(itemviews)
