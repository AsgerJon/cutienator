//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgstyle_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QSvgStyleProperty that Python can take functions over in. Every QSvgStyleProperty
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgStylePropertyCall0)(const void *, QPainter *, const QSvgNode *, QSvgExtraStates *, int *);
typedef void (*CuteQSvgStylePropertyCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgStylePropertyCall2)(const void *, int *);
typedef bool (*CuteQSvgStylePropertyCall3)(const void *, int *);
class CuteQSvgStyleProperty : public QSvgStyleProperty {
public:
  using QSvgStyleProperty::QSvgStyleProperty;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17QSvgStyleProperty5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QSvgStyleProperty6revertEP8QPainterR15QSvgExtraStates")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QSvgStyleProperty4typeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QSvgStyleProperty9isDefaultEv")) {
      taken[3] = call;
      return true;
    }
    return false;
  }

  //  void QSvgStyleProperty::apply(QPainter *p, const QSvgNode *node,
  //      QSvgExtraStates &states)
  void apply(
      QPainter *p,
      const QSvgNode *node,
      QSvgExtraStates &states) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgStylePropertyCall0 call = reinterpret_cast<CuteQSvgStylePropertyCall0>(taken[0]);
      call(this, p, node, &states, &handled);
      if (handled) return;
    }
  }

  //  void QSvgStyleProperty::revert(QPainter *p, QSvgExtraStates &states)
  void revert(QPainter *p, QSvgExtraStates &states) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgStylePropertyCall1 call = reinterpret_cast<CuteQSvgStylePropertyCall1>(taken[1]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
  }

  //  Type QSvgStyleProperty::type() const
  QSvgStyleProperty::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgStylePropertyCall2 call = reinterpret_cast<CuteQSvgStylePropertyCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgStyleProperty::Type>(given);
    }
    return QSvgStyleProperty::Type();
  }

  //  bool QSvgStyleProperty::isDefault() const
  bool isDefault() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgStylePropertyCall3 call = reinterpret_cast<CuteQSvgStylePropertyCall3>(taken[3]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgStyleProperty::isDefault();
  }
};

//  QSvgStyleProperty::~QSvgStyleProperty()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSvgStylePropertyD1Ev(QSvgStyleProperty *self) {
  delete self;
}

//  void QSvgStyleProperty::apply(QPainter *p, const QSvgNode *node,
//      QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSvgStyleProperty5applyEP8QPainterPK8QSvgNodeR15QSvgExtraStates(
    QSvgStyleProperty *self,
    QPainter *p,
    const QSvgNode *node,
    QSvgExtraStates *states) {
  self->apply(p, node, *states);
}

//  void QSvgStyleProperty::revert(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSvgStyleProperty6revertEP8QPainterR15QSvgExtraStates(
    QSvgStyleProperty *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->revert(p, *states);
}

//  Type QSvgStyleProperty::type() const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty::Type ritual_ZNK17QSvgStyleProperty4typeEv(
    const QSvgStyleProperty *self) {
  return self->type();
}

//  bool QSvgStyleProperty::isDefault() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QSvgStyleProperty9isDefaultEv(
    const QSvgStyleProperty *self) {
  return self->isDefault();
}

//  a Python function taken by a CuteQSvgStyleProperty, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgStyleProperty(
    QSvgStyleProperty *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgStyleProperty *>(self)->take(key, call);
}

//  bool QSvgStyleProperty::isDefault() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QSvgStyleProperty9isDefaultEv(
    const QSvgStyleProperty *self) {
  return self->QSvgStyleProperty::isDefault();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<QSvgStyleProperty *>::QList()
extern "C" Q_DECL_EXPORT
QList<QSvgStyleProperty *> *ritual_list_make_QSvgStyleProperty_ptr() {
  return new QList<QSvgStyleProperty *>();
}

//  void QList<QSvgStyleProperty *>::append(const QSvgStyleProperty * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSvgStyleProperty_ptr(
    QList<QSvgStyleProperty *> *self,
    QSvgStyleProperty *element) {
  self->append(element);
}

//  qsizetype QList<QSvgStyleProperty *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSvgStyleProperty_ptr(
    const QList<QSvgStyleProperty *> *self) {
  return self->size();
}

//  const QSvgStyleProperty * &QList<QSvgStyleProperty *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty *ritual_list_at_QSvgStyleProperty_ptr(
    const QList<QSvgStyleProperty *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QSvgStyleProperty *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSvgStyleProperty_ptr(
    QList<QSvgStyleProperty *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSvgStyleProperty::QSvgStyleProperty()
extern "C" Q_DECL_EXPORT
QSvgStyleProperty *ritual_ZN17QSvgStylePropertyC1Ev() {
  return new CuteQSvgStyleProperty();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgStyleProperty, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgStyleProperty() {
  return new QMetaType(QMetaType::fromType<QSvgStyleProperty>());
}

//  the QMetaType of QList<QSvgStyleProperty *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSvgStyleProperty_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QSvgStyleProperty *>>());
}

//  the QMetaSequence of QList<QSvgStyleProperty *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSvgStyleProperty_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSvgStyleProperty *>>());
}
