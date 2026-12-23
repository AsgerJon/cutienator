//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qquicktextdocument.h, Qt 6.12.0. Changes made here are lost,
//  save what 'setTextDocument' does after Qt's own, written by hand on
//  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtQuick/QtQuick>
#include <QtCore/private/qobject_p.h>
#include <QtGui/qtextdocument.h>
#include <QtQuick/qquicktextdocument.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQuickTextDocument that Python can take functions over in. Every QQuickTextDocument
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickTextDocumentCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickTextDocumentCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTextDocumentCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTextDocumentCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTextDocumentCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTextDocumentCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickTextDocumentCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickTextDocument : public QQuickTextDocument {
public:
  using QQuickTextDocument::QQuickTextDocument;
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
      CuteQQuickTextDocumentCall0 cuteCall = reinterpret_cast<CuteQQuickTextDocumentCall0>(taken[0]);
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
      CuteQQuickTextDocumentCall1 cuteCall = reinterpret_cast<CuteQQuickTextDocumentCall1>(taken[1]);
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
      CuteQQuickTextDocumentCall2 cuteCall = reinterpret_cast<CuteQQuickTextDocumentCall2>(taken[2]);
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
      CuteQQuickTextDocumentCall3 cuteCall = reinterpret_cast<CuteQQuickTextDocumentCall3>(taken[3]);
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
      CuteQQuickTextDocumentCall4 cuteCall = reinterpret_cast<CuteQQuickTextDocumentCall4>(taken[4]);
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
      CuteQQuickTextDocumentCall5 cuteCall = reinterpret_cast<CuteQQuickTextDocumentCall5>(taken[5]);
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
      CuteQQuickTextDocumentCall6 cuteCall = reinterpret_cast<CuteQQuickTextDocumentCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickTextDocument::metaObject();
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
    return QQuickTextDocument::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickTextDocument::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QQuickTextDocument10metaObjectEv(
    const QQuickTextDocument *self) {
  return self->metaObject();
}

//  void *QQuickTextDocument::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QQuickTextDocument11qt_metacastEPKc(
    QQuickTextDocument *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickTextDocument::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QQuickTextDocument11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickTextDocument *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickTextDocument::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QQuickTextDocument2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickTextDocument::tr(s, c, n));
}

//  QQuickTextDocument::QQuickTextDocument(QQuickItem *parent)
extern "C" Q_DECL_EXPORT
QQuickTextDocument *ritual_ZN18QQuickTextDocumentC1EP10QQuickItem(
    QQuickItem *parent) {
  return new CuteQQuickTextDocument(parent);
}

//  QUrl QQuickTextDocument::source() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK18QQuickTextDocument6sourceEv(
    const QQuickTextDocument *self) {
  return new QUrl(self->source());
}

//  void QQuickTextDocument::setSource(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickTextDocument9setSourceERK4QUrl(
    QQuickTextDocument *self,
    const QUrl *url) {
  self->setSource(*url);
}

//  bool QQuickTextDocument::isModified() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQuickTextDocument10isModifiedEv(
    const QQuickTextDocument *self) {
  return self->isModified();
}

//  void QQuickTextDocument::setModified(bool modified)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickTextDocument11setModifiedEb(
    QQuickTextDocument *self,
    bool modified) {
  self->setModified(modified);
}

//  QTextDocument *QQuickTextDocument::textDocument() const
extern "C" Q_DECL_EXPORT
QTextDocument *ritual_ZNK18QQuickTextDocument12textDocumentEv(
    const QQuickTextDocument *self) {
  return self->textDocument();
}

//  void QQuickTextDocument::setTextDocument(QTextDocument *document)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickTextDocument15setTextDocumentEP13QTextDocument(
    QQuickTextDocument *self,
    QTextDocument *document) {
  self->setTextDocument(document);
  //  By hand on 2026-12-23 (the ledger's P251): the TextEdit reads through
  //  the address of a document that is gone. It gets an empty one of its own.
  if (document)
    QObject::connect(
        document, &QObject::destroyed, self,
        [self](const QObject *gone) {
          //  One that goes itself has let go of what knows its document.
          QObject *const editor = self->parent();
          if (editor && !QObjectPrivate::get(editor)->isDeletingChildren &&
              self->textDocument() == gone)
            self->setTextDocument(new QTextDocument(editor));
        },
        Qt::DirectConnection);
}

//  void QQuickTextDocument::save()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickTextDocument4saveEv(QQuickTextDocument *self) {
  self->save();
}

//  void QQuickTextDocument::saveAs(const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickTextDocument6saveAsERK4QUrl(
    QQuickTextDocument *self,
    const QUrl *url) {
  self->saveAs(*url);
}

//  Status QQuickTextDocument::status() const
extern "C" Q_DECL_EXPORT
QQuickTextDocument::Status ritual_ZNK18QQuickTextDocument6statusEv(
    const QQuickTextDocument *self) {
  return self->status();
}

//  QString QQuickTextDocument::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QQuickTextDocument11errorStringEv(
    const QQuickTextDocument *self) {
  return new QString(self->errorString());
}

//  void QQuickTextDocument::textDocumentChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickTextDocument19textDocumentChangedEv(
    QQuickTextDocument *self) {
  self->textDocumentChanged();
}

//  void QQuickTextDocument::sourceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickTextDocument13sourceChangedEv(
    QQuickTextDocument *self) {
  self->sourceChanged();
}

//  void QQuickTextDocument::modifiedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickTextDocument15modifiedChangedEv(
    QQuickTextDocument *self) {
  self->modifiedChanged();
}

//  void QQuickTextDocument::statusChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickTextDocument13statusChangedEv(
    QQuickTextDocument *self) {
  self->statusChanged();
}

//  void QQuickTextDocument::errorStringChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickTextDocument18errorStringChangedEv(
    QQuickTextDocument *self) {
  self->errorStringChanged();
}

//  a Python function taken by a CuteQQuickTextDocument, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickTextDocument(
    QQuickTextDocument *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickTextDocument *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickTextDocument, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickTextDocument() {
  return &QQuickTextDocument::staticMetaObject;
}
