//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qundogroup.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQUndoGroup', 'CutePlacedQUndoGroup',
//  'ritual_cute_placed_size_QUndoGroup', 'ritual_cute_place_QUndoGroup',
//  written by hand on 2026-12-24, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(undogroup)
#if QT_CONFIG(undogroup)
#include <QtGui/qundogroup.h>
#include <QtCore/qstring.h>
#include <QtGui/qundostack.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QUndoGroup that Python can take functions over in. Every QUndoGroup
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQUndoGroupCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQUndoGroupCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQUndoGroupCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQUndoGroupCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQUndoGroupCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQUndoGroupCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQUndoGroupCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQUndoGroup : public QUndoGroup {
public:
  using QUndoGroup::QUndoGroup;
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
      int cuteHandled = 0;
      CuteQUndoGroupCall0 cuteCall = reinterpret_cast<CuteQUndoGroupCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQUndoGroupCall1 cuteCall = reinterpret_cast<CuteQUndoGroupCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQUndoGroupCall2 cuteCall = reinterpret_cast<CuteQUndoGroupCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQUndoGroupCall3 cuteCall = reinterpret_cast<CuteQUndoGroupCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQUndoGroupCall4 cuteCall = reinterpret_cast<CuteQUndoGroupCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQUndoGroupCall5 cuteCall = reinterpret_cast<CuteQUndoGroupCall5>(taken[5]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQUndoGroupCall6 cuteCall = reinterpret_cast<CuteQUndoGroupCall6>(taken[6]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QUndoGroup::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
                            cuteArguments))
      return -1;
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
    return QUndoGroup::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QUndoGroup::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QUndoGroup10metaObjectEv(
    const QUndoGroup *self) {
  return self->metaObject();
}

//  void *QUndoGroup::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QUndoGroup11qt_metacastEPKc(
    QUndoGroup *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QUndoGroup::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QUndoGroup11qt_metacallEN11QMetaObject4CallEiPPv(
    QUndoGroup *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QUndoGroup::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QUndoGroup2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QUndoGroup::tr(s, c, n));
}

//  QUndoGroup::QUndoGroup(QObject *parent)
extern "C" Q_DECL_EXPORT
QUndoGroup *ritual_ZN10QUndoGroupC1EP7QObject(QObject *parent) {
  return new CuteQUndoGroup(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQUndoGroup final : public CuteQUndoGroup {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQUndoGroup(CuteEnd end)
      : CuteQUndoGroup(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQUndoGroup() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QUndoGroup(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQUndoGroup));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QUndoGroup *ritual_cute_place_QUndoGroup(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQUndoGroup(
      reinterpret_cast<CutePlacedQUndoGroup::CuteEnd>(end));
}

//  QUndoGroup::~QUndoGroup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QUndoGroupD1Ev(QUndoGroup *self) {
  delete self;
}

//  void QUndoGroup::addStack(QUndoStack *stack)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QUndoGroup8addStackEP10QUndoStack(
    QUndoGroup *self,
    QUndoStack *stack) {
  self->addStack(stack);
}

//  void QUndoGroup::removeStack(QUndoStack *stack)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QUndoGroup11removeStackEP10QUndoStack(
    QUndoGroup *self,
    QUndoStack *stack) {
  self->removeStack(stack);
}

//  QList<QUndoStack *> QUndoGroup::stacks() const
extern "C" Q_DECL_EXPORT
QList<QUndoStack *> *ritual_ZNK10QUndoGroup6stacksEv(
    const QUndoGroup *self) {
  return new QList<QUndoStack *>(self->stacks());
}

//  QUndoStack *QUndoGroup::activeStack() const
extern "C" Q_DECL_EXPORT
QUndoStack *ritual_ZNK10QUndoGroup11activeStackEv(const QUndoGroup *self) {
  return self->activeStack();
}

#if !defined(QT_NO_ACTION)
//  QAction *QUndoGroup::createUndoAction(QObject *parent, const QString
//      &prefix) const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK10QUndoGroup16createUndoActionEP7QObjectRK7QString(
    const QUndoGroup *self,
    QObject *parent,
    const QString *prefix) {
  return self->createUndoAction(parent, *prefix);
}
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
//  QAction *QUndoGroup::createRedoAction(QObject *parent, const QString
//      &prefix) const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK10QUndoGroup16createRedoActionEP7QObjectRK7QString(
    const QUndoGroup *self,
    QObject *parent,
    const QString *prefix) {
  return self->createRedoAction(parent, *prefix);
}
#endif  // !defined(QT_NO_ACTION)

//  bool QUndoGroup::canUndo() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QUndoGroup7canUndoEv(const QUndoGroup *self) {
  return self->canUndo();
}

//  bool QUndoGroup::canRedo() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QUndoGroup7canRedoEv(const QUndoGroup *self) {
  return self->canRedo();
}

//  QString QUndoGroup::undoText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QUndoGroup8undoTextEv(const QUndoGroup *self) {
  return new QString(self->undoText());
}

//  QString QUndoGroup::redoText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QUndoGroup8redoTextEv(const QUndoGroup *self) {
  return new QString(self->redoText());
}

//  bool QUndoGroup::isClean() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QUndoGroup7isCleanEv(const QUndoGroup *self) {
  return self->isClean();
}

//  void QUndoGroup::undo()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QUndoGroup4undoEv(QUndoGroup *self) {
  self->undo();
}

//  void QUndoGroup::redo()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QUndoGroup4redoEv(QUndoGroup *self) {
  self->redo();
}

//  void QUndoGroup::setActiveStack(QUndoStack *stack)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QUndoGroup14setActiveStackEP10QUndoStack(
    QUndoGroup *self,
    QUndoStack *stack) {
  self->setActiveStack(stack);
}

//  void QUndoGroup::activeStackChanged(QUndoStack *stack)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QUndoGroup18activeStackChangedEP10QUndoStack(
    QUndoGroup *self,
    QUndoStack *stack) {
  self->activeStackChanged(stack);
}

//  void QUndoGroup::indexChanged(int idx)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QUndoGroup12indexChangedEi(QUndoGroup *self, int idx) {
  self->indexChanged(idx);
}

//  void QUndoGroup::cleanChanged(bool clean)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QUndoGroup12cleanChangedEb(QUndoGroup *self, bool clean) {
  self->cleanChanged(clean);
}

//  void QUndoGroup::canUndoChanged(bool canUndo)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QUndoGroup14canUndoChangedEb(
    QUndoGroup *self,
    bool canUndo) {
  self->canUndoChanged(canUndo);
}

//  void QUndoGroup::canRedoChanged(bool canRedo)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QUndoGroup14canRedoChangedEb(
    QUndoGroup *self,
    bool canRedo) {
  self->canRedoChanged(canRedo);
}

//  void QUndoGroup::undoTextChanged(const QString &undoText)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QUndoGroup15undoTextChangedERK7QString(
    QUndoGroup *self,
    const QString *undoText) {
  self->undoTextChanged(*undoText);
}

//  void QUndoGroup::redoTextChanged(const QString &redoText)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QUndoGroup15redoTextChangedERK7QString(
    QUndoGroup *self,
    const QString *redoText) {
  self->redoTextChanged(*redoText);
}

//  a Python function taken by a CuteQUndoGroup, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QUndoGroup(QUndoGroup *self, const char *key, void *call) {
  return static_cast<CuteQUndoGroup *>(self)->take(key, call);
}

//  the method list moc wrote for QUndoGroup, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QUndoGroup() {
  return &QUndoGroup::staticMetaObject;
}

#endif  // QT_CONFIG(undogroup)
#endif  // QT_CONFIG(undogroup)
