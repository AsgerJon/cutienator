//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitemview_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickitemview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQuickItemViewAttached that Python can take functions over in. Every QQuickItemViewAttached
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickItemViewAttachedCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickItemViewAttachedCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickItemViewAttachedCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickItemViewAttachedCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickItemViewAttachedCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickItemViewAttachedCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickItemViewAttachedCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickItemViewAttached : public QQuickItemViewAttached {
public:
  using QQuickItemViewAttached::QQuickItemViewAttached;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickItemViewAttachedCall0 call = reinterpret_cast<CuteQQuickItemViewAttachedCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickItemViewAttachedCall1 call = reinterpret_cast<CuteQQuickItemViewAttachedCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickItemViewAttachedCall2 call = reinterpret_cast<CuteQQuickItemViewAttachedCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickItemViewAttachedCall3 call = reinterpret_cast<CuteQQuickItemViewAttachedCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickItemViewAttachedCall4 call = reinterpret_cast<CuteQQuickItemViewAttachedCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickItemViewAttachedCall5 call = reinterpret_cast<CuteQQuickItemViewAttachedCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickItemViewAttachedCall6 call = reinterpret_cast<CuteQQuickItemViewAttachedCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QQuickItemViewAttached::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QQuickItemViewAttached::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickItemViewAttached::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QQuickItemViewAttached10metaObjectEv(
    const QQuickItemViewAttached *self) {
  return self->metaObject();
}

//  void *QQuickItemViewAttached::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QQuickItemViewAttached11qt_metacastEPKc(
    QQuickItemViewAttached *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickItemViewAttached::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QQuickItemViewAttached11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickItemViewAttached *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickItemViewAttached::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN22QQuickItemViewAttached2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickItemViewAttached::tr(s, c, n));
}

//  QQuickItemViewAttached::QQuickItemViewAttached(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickItemViewAttached *ritual_ZN22QQuickItemViewAttachedC1EP7QObject(
    QObject *parent) {
  return new CuteQQuickItemViewAttached(parent);
}

//  QQuickItemViewAttached::~QQuickItemViewAttached()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickItemViewAttachedD1Ev(QQuickItemViewAttached *self) {
  delete self;
}

//  bool QQuickItemViewAttached::isCurrentItem() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickItemViewAttached13isCurrentItemEv(
    const QQuickItemViewAttached *self) {
  return self->isCurrentItem();
}

//  void QQuickItemViewAttached::setIsCurrentItem(bool c)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickItemViewAttached16setIsCurrentItemEb(
    QQuickItemViewAttached *self,
    bool c) {
  self->setIsCurrentItem(c);
}

//  bool QQuickItemViewAttached::delayRemove() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickItemViewAttached11delayRemoveEv(
    const QQuickItemViewAttached *self) {
  return self->delayRemove();
}

//  void QQuickItemViewAttached::setDelayRemove(bool delay)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickItemViewAttached14setDelayRemoveEb(
    QQuickItemViewAttached *self,
    bool delay) {
  self->setDelayRemove(delay);
}

//  QString QQuickItemViewAttached::section() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QQuickItemViewAttached7sectionEv(
    const QQuickItemViewAttached *self) {
  return new QString(self->section());
}

//  void QQuickItemViewAttached::setSection(const QString &sect)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickItemViewAttached10setSectionERK7QString(
    QQuickItemViewAttached *self,
    const QString *sect) {
  self->setSection(*sect);
}

//  QString QQuickItemViewAttached::prevSection() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QQuickItemViewAttached11prevSectionEv(
    const QQuickItemViewAttached *self) {
  return new QString(self->prevSection());
}

//  void QQuickItemViewAttached::setPrevSection(const QString &sect)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickItemViewAttached14setPrevSectionERK7QString(
    QQuickItemViewAttached *self,
    const QString *sect) {
  self->setPrevSection(*sect);
}

//  QString QQuickItemViewAttached::nextSection() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QQuickItemViewAttached11nextSectionEv(
    const QQuickItemViewAttached *self) {
  return new QString(self->nextSection());
}

//  void QQuickItemViewAttached::setNextSection(const QString &sect)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickItemViewAttached14setNextSectionERK7QString(
    QQuickItemViewAttached *self,
    const QString *sect) {
  self->setNextSection(*sect);
}

//  void QQuickItemViewAttached::setSections(const QString &prev, const
//      QString &sect, const QString &next)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickItemViewAttached11setSectionsERK7QStringS2_S2_(
    QQuickItemViewAttached *self,
    const QString *prev,
    const QString *sect,
    const QString *next) {
  self->setSections(*prev, *sect, *next);
}

//  void QQuickItemViewAttached::emitAdd()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickItemViewAttached7emitAddEv(
    QQuickItemViewAttached *self) {
  self->emitAdd();
}

//  void QQuickItemViewAttached::emitRemove()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickItemViewAttached10emitRemoveEv(
    QQuickItemViewAttached *self) {
  self->emitRemove();
}

//  void QQuickItemViewAttached::viewChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickItemViewAttached11viewChangedEv(
    QQuickItemViewAttached *self) {
  self->viewChanged();
}

//  void QQuickItemViewAttached::currentItemChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickItemViewAttached18currentItemChangedEv(
    QQuickItemViewAttached *self) {
  self->currentItemChanged();
}

//  void QQuickItemViewAttached::delayRemoveChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickItemViewAttached18delayRemoveChangedEv(
    QQuickItemViewAttached *self) {
  self->delayRemoveChanged();
}

//  void QQuickItemViewAttached::add()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickItemViewAttached3addEv(QQuickItemViewAttached *self) {
  self->add();
}

//  void QQuickItemViewAttached::remove()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickItemViewAttached6removeEv(
    QQuickItemViewAttached *self) {
  self->remove();
}

//  void QQuickItemViewAttached::sectionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickItemViewAttached14sectionChangedEv(
    QQuickItemViewAttached *self) {
  self->sectionChanged();
}

//  void QQuickItemViewAttached::prevSectionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickItemViewAttached18prevSectionChangedEv(
    QQuickItemViewAttached *self) {
  self->prevSectionChanged();
}

//  void QQuickItemViewAttached::nextSectionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickItemViewAttached18nextSectionChangedEv(
    QQuickItemViewAttached *self) {
  self->nextSectionChanged();
}

//  void QQuickItemViewAttached::pooled()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickItemViewAttached6pooledEv(
    QQuickItemViewAttached *self) {
  self->pooled();
}

//  void QQuickItemViewAttached::reused()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickItemViewAttached6reusedEv(
    QQuickItemViewAttached *self) {
  self->reused();
}

//  a Python function taken by a CuteQQuickItemViewAttached, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickItemViewAttached(
    QQuickItemViewAttached *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickItemViewAttached *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickItemViewAttached, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickItemViewAttached() {
  return &QQuickItemViewAttached::staticMetaObject;
}

#endif  // QT_CONFIG(quick_itemview)
#endif  // QT_CONFIG(quick_itemview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_itemview)
#if QT_CONFIG(quick_itemview)

//  reads the data member bool QQuickItemViewAttached::m_isCurrent
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickItemViewAttached11m_isCurrent(
    QQuickItemViewAttached *self) {
  return self->m_isCurrent;
}

//  writes the data member bool QQuickItemViewAttached::m_isCurrent
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickItemViewAttached11m_isCurrent(
    QQuickItemViewAttached *self,
    bool value) {
  self->m_isCurrent = value;
}

//  reads the data member bool QQuickItemViewAttached::m_delayRemove
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickItemViewAttached13m_delayRemove(
    QQuickItemViewAttached *self) {
  return self->m_delayRemove;
}

//  writes the data member bool QQuickItemViewAttached::m_delayRemove
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickItemViewAttached13m_delayRemove(
    QQuickItemViewAttached *self,
    bool value) {
  self->m_delayRemove = value;
}

//  reads the data member QString QQuickItemViewAttached::m_section
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QQuickItemViewAttached9m_section(
    QQuickItemViewAttached *self) {
  return new QString(self->m_section);
}

//  writes the data member QString QQuickItemViewAttached::m_section
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickItemViewAttached9m_section(
    QQuickItemViewAttached *self,
    const QString *value) {
  self->m_section = *value;
}

//  reads the data member QString QQuickItemViewAttached::m_prevSection
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QQuickItemViewAttached13m_prevSection(
    QQuickItemViewAttached *self) {
  return new QString(self->m_prevSection);
}

//  writes the data member QString QQuickItemViewAttached::m_prevSection
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickItemViewAttached13m_prevSection(
    QQuickItemViewAttached *self,
    const QString *value) {
  self->m_prevSection = *value;
}

//  reads the data member QString QQuickItemViewAttached::m_nextSection
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QQuickItemViewAttached13m_nextSection(
    QQuickItemViewAttached *self) {
  return new QString(self->m_nextSection);
}

//  writes the data member QString QQuickItemViewAttached::m_nextSection
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickItemViewAttached13m_nextSection(
    QQuickItemViewAttached *self,
    const QString *value) {
  self->m_nextSection = *value;
}

#endif  // QT_CONFIG(quick_itemview)
#endif  // QT_CONFIG(quick_itemview)
