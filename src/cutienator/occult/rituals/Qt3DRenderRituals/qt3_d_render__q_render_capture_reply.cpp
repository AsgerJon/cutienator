//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/qrendercapture.h, Qt 6.12.0. Changes made here are lost.
#include <Qt3DRender/qrendercapture.h>
#include <QtCore/qstring.h>
#include <QtGui/qimage.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A Qt3DRender::QRenderCaptureReply that Python can take functions over in. Every Qt3DRender::QRenderCaptureReply
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QRenderCaptureReplyCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QRenderCaptureReplyCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QRenderCaptureReplyCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QRenderCaptureReplyCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QRenderCaptureReplyCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QRenderCaptureReplyCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QRenderCaptureReplyCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DRender_QRenderCaptureReply : public Qt3DRender::QRenderCaptureReply {
public:
  using Qt3DRender::QRenderCaptureReply::QRenderCaptureReply;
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
      CuteQt3DRender_QRenderCaptureReplyCall0 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderCaptureReplyCall0>(taken[0]);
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
      CuteQt3DRender_QRenderCaptureReplyCall1 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderCaptureReplyCall1>(taken[1]);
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
      CuteQt3DRender_QRenderCaptureReplyCall2 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderCaptureReplyCall2>(taken[2]);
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
      CuteQt3DRender_QRenderCaptureReplyCall3 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderCaptureReplyCall3>(taken[3]);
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
      CuteQt3DRender_QRenderCaptureReplyCall4 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderCaptureReplyCall4>(taken[4]);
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
      CuteQt3DRender_QRenderCaptureReplyCall5 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderCaptureReplyCall5>(taken[5]);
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
      CuteQt3DRender_QRenderCaptureReplyCall6 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderCaptureReplyCall6>(taken[6]);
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

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : Qt3DRender::QRenderCaptureReply::metaObject();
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
    return Qt3DRender::QRenderCaptureReply::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DRender::QRenderCaptureReply::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender19QRenderCaptureReply10metaObjectEv(
    const Qt3DRender::QRenderCaptureReply *self) {
  return self->metaObject();
}

//  void *Qt3DRender::QRenderCaptureReply::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender19QRenderCaptureReply11qt_metacastEPKc(
    Qt3DRender::QRenderCaptureReply *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DRender::QRenderCaptureReply::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender19QRenderCaptureReply11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::QRenderCaptureReply *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::QRenderCaptureReply::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender19QRenderCaptureReply2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DRender::QRenderCaptureReply::tr(s, c, n));
}

//  QImage Qt3DRender::QRenderCaptureReply::image() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK10Qt3DRender19QRenderCaptureReply5imageEv(
    const Qt3DRender::QRenderCaptureReply *self) {
  return new QImage(self->image());
}

//  int Qt3DRender::QRenderCaptureReply::captureId() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender19QRenderCaptureReply9captureIdEv(
    const Qt3DRender::QRenderCaptureReply *self) {
  return self->captureId();
}

//  bool Qt3DRender::QRenderCaptureReply::isComplete() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender19QRenderCaptureReply10isCompleteEv(
    const Qt3DRender::QRenderCaptureReply *self) {
  return self->isComplete();
}

//  bool Qt3DRender::QRenderCaptureReply::saveImage(const QString &fileName)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender19QRenderCaptureReply9saveImageERK7QString(
    const Qt3DRender::QRenderCaptureReply *self,
    const QString *fileName) {
  return self->saveImage(*fileName);
}

//  void Qt3DRender::QRenderCaptureReply::completed()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender19QRenderCaptureReply9completedEv(
    Qt3DRender::QRenderCaptureReply *self) {
  self->completed();
}




//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<Qt3DRender::QRenderCaptureReply *>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QRenderCaptureReply *> *ritual_list_make_Qt3DRender__QRenderCaptureReply_ptr() {
  return new QList<Qt3DRender::QRenderCaptureReply *>();
}

//  void QList<Qt3DRender::QRenderCaptureReply *>::append(const
//      Qt3DRender::QRenderCaptureReply * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DRender__QRenderCaptureReply_ptr(
    QList<Qt3DRender::QRenderCaptureReply *> *self,
    Qt3DRender::QRenderCaptureReply *element) {
  self->append(element);
}

//  qsizetype QList<Qt3DRender::QRenderCaptureReply *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DRender__QRenderCaptureReply_ptr(
    const QList<Qt3DRender::QRenderCaptureReply *> *self) {
  return self->size();
}

//  const Qt3DRender::QRenderCaptureReply *
//      &QList<Qt3DRender::QRenderCaptureReply *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderCaptureReply *ritual_list_at_Qt3DRender__QRenderCaptureReply_ptr(
    const QList<Qt3DRender::QRenderCaptureReply *> *self,
    long long index) {
  return self->at(index);
}

//  QList<Qt3DRender::QRenderCaptureReply *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DRender__QRenderCaptureReply_ptr(
    QList<Qt3DRender::QRenderCaptureReply *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<Qt3DRender::QRenderCaptureReply *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DRender__QRenderCaptureReply_ptr() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DRender::QRenderCaptureReply *>>());
}

//  the QMetaSequence of QList<Qt3DRender::QRenderCaptureReply *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DRender__QRenderCaptureReply_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DRender::QRenderCaptureReply *>>());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  a Python function taken by a CuteQt3DRender_QRenderCaptureReply, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QRenderCaptureReply(
    Qt3DRender::QRenderCaptureReply *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QRenderCaptureReply *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DRender::QRenderCaptureReply, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_QRenderCaptureReply() {
  return &Qt3DRender::QRenderCaptureReply::staticMetaObject;
}
