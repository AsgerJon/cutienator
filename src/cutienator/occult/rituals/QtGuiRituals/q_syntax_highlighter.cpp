//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qsyntaxhighlighter.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQSyntaxHighlighter', 'CutePlacedQSyntaxHighlighter',
//  'ritual_cute_placed_size_QSyntaxHighlighter',
//  'ritual_cute_place_QSyntaxHighlighter', written by hand on 2026-12-24,
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_SYNTAXHIGHLIGHTER)
#include <QtGui/qsyntaxhighlighter.h>
#include <QtCore/qstring.h>
#include <QtGui/qtextobject.h>
#include <QtGui/qtextformat.h>
#include <QtGui/qcolor.h>
#include <QtGui/qfont.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QSyntaxHighlighter that Python can take functions over in. Every QSyntaxHighlighter
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_SYNTAXHIGHLIGHTER)
typedef void (*CuteQSyntaxHighlighterCall0)(const void *, const QString *, int *);
#endif  // !defined(QT_NO_SYNTAXHIGHLIGHTER)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSyntaxHighlighterCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSyntaxHighlighterCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSyntaxHighlighterCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSyntaxHighlighterCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSyntaxHighlighterCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSyntaxHighlighterCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSyntaxHighlighterCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSyntaxHighlighter : public QSyntaxHighlighter {
public:
  using QSyntaxHighlighter::QSyntaxHighlighter;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_SYNTAXHIGHLIGHTER)
    if (!std::strcmp(key, "_ZN18QSyntaxHighlighter14highlightBlockERK7QString")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_SYNTAXHIGHLIGHTER)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_SYNTAXHIGHLIGHTER)
  //  void QSyntaxHighlighter::highlightBlock(const QString &text)
  void highlightBlock(const QString &text) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSyntaxHighlighterCall0 cuteCall = reinterpret_cast<CuteQSyntaxHighlighterCall0>(taken[0]);
      cuteCall(this, &text, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // !defined(QT_NO_SYNTAXHIGHLIGHTER)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSyntaxHighlighterCall1 cuteCall = reinterpret_cast<CuteQSyntaxHighlighterCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSyntaxHighlighterCall2 cuteCall = reinterpret_cast<CuteQSyntaxHighlighterCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSyntaxHighlighterCall3 cuteCall = reinterpret_cast<CuteQSyntaxHighlighterCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSyntaxHighlighterCall4 cuteCall = reinterpret_cast<CuteQSyntaxHighlighterCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSyntaxHighlighterCall5 cuteCall = reinterpret_cast<CuteQSyntaxHighlighterCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSyntaxHighlighterCall6 cuteCall = reinterpret_cast<CuteQSyntaxHighlighterCall6>(taken[6]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSyntaxHighlighterCall7 cuteCall = reinterpret_cast<CuteQSyntaxHighlighterCall7>(taken[7]);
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
    return QSyntaxHighlighter::metaObject();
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
    return QSyntaxHighlighter::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSyntaxHighlighter::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QSyntaxHighlighter10metaObjectEv(
    const QSyntaxHighlighter *self) {
  return self->metaObject();
}

//  void *QSyntaxHighlighter::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QSyntaxHighlighter11qt_metacastEPKc(
    QSyntaxHighlighter *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSyntaxHighlighter::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QSyntaxHighlighter11qt_metacallEN11QMetaObject4CallEiPPv(
    QSyntaxHighlighter *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSyntaxHighlighter::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QSyntaxHighlighter2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSyntaxHighlighter::tr(s, c, n));
}

//  QSyntaxHighlighter::QSyntaxHighlighter(QObject *parent)
extern "C" Q_DECL_EXPORT
QSyntaxHighlighter *ritual_ZN18QSyntaxHighlighterC1EP7QObject(
    QObject *parent) {
  return new CuteQSyntaxHighlighter(parent);
}

//  QSyntaxHighlighter::QSyntaxHighlighter(QTextDocument *parent)
extern "C" Q_DECL_EXPORT
QSyntaxHighlighter *ritual_ZN18QSyntaxHighlighterC1EP13QTextDocument(
    QTextDocument *parent) {
  return new CuteQSyntaxHighlighter(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQSyntaxHighlighter final : public CuteQSyntaxHighlighter {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQSyntaxHighlighter(CuteEnd end)
      : CuteQSyntaxHighlighter(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQSyntaxHighlighter() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QSyntaxHighlighter(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQSyntaxHighlighter));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QSyntaxHighlighter *ritual_cute_place_QSyntaxHighlighter(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQSyntaxHighlighter(
      reinterpret_cast<CutePlacedQSyntaxHighlighter::CuteEnd>(end));
}

//  QSyntaxHighlighter::~QSyntaxHighlighter()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSyntaxHighlighterD1Ev(QSyntaxHighlighter *self) {
  delete self;
}

//  void QSyntaxHighlighter::setDocument(QTextDocument *doc)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSyntaxHighlighter11setDocumentEP13QTextDocument(
    QSyntaxHighlighter *self,
    QTextDocument *doc) {
  self->setDocument(doc);
}

//  QTextDocument *QSyntaxHighlighter::document() const
extern "C" Q_DECL_EXPORT
QTextDocument *ritual_ZNK18QSyntaxHighlighter8documentEv(
    const QSyntaxHighlighter *self) {
  return self->document();
}

//  void QSyntaxHighlighter::rehighlight()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSyntaxHighlighter11rehighlightEv(QSyntaxHighlighter *self) {
  self->rehighlight();
}

//  void QSyntaxHighlighter::rehighlightBlock(const QTextBlock &block)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSyntaxHighlighter16rehighlightBlockERK10QTextBlock(
    QSyntaxHighlighter *self,
    const QTextBlock *block) {
  self->rehighlightBlock(*block);
}

//  void QSyntaxHighlighter::highlightBlock(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSyntaxHighlighter14highlightBlockERK7QString(
    QSyntaxHighlighter *self,
    const QString *text) {
  self->highlightBlock(*text);
}

//  void QSyntaxHighlighter::setFormat(int start, int count, const
//      QTextCharFormat &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSyntaxHighlighter9setFormatEiiRK15QTextCharFormat(
    QSyntaxHighlighter *self,
    int start,
    int count,
    const QTextCharFormat *format) {
  self->setFormat(start, count, *format);
}

//  void QSyntaxHighlighter::setFormat(int start, int count, const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSyntaxHighlighter9setFormatEiiRK6QColor(
    QSyntaxHighlighter *self,
    int start,
    int count,
    const QColor *color) {
  self->setFormat(start, count, *color);
}

//  void QSyntaxHighlighter::setFormat(int start, int count, const QFont
//      &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSyntaxHighlighter9setFormatEiiRK5QFont(
    QSyntaxHighlighter *self,
    int start,
    int count,
    const QFont *font) {
  self->setFormat(start, count, *font);
}

//  QTextCharFormat QSyntaxHighlighter::format(int pos) const
extern "C" Q_DECL_EXPORT
QTextCharFormat *ritual_ZNK18QSyntaxHighlighter6formatEi(
    const QSyntaxHighlighter *self,
    int pos) {
  return new QTextCharFormat(self->format(pos));
}

//  int QSyntaxHighlighter::previousBlockState() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QSyntaxHighlighter18previousBlockStateEv(
    const QSyntaxHighlighter *self) {
  return self->previousBlockState();
}

//  int QSyntaxHighlighter::currentBlockState() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QSyntaxHighlighter17currentBlockStateEv(
    const QSyntaxHighlighter *self) {
  return self->currentBlockState();
}

//  void QSyntaxHighlighter::setCurrentBlockState(int newState)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSyntaxHighlighter20setCurrentBlockStateEi(
    QSyntaxHighlighter *self,
    int newState) {
  self->setCurrentBlockState(newState);
}

//  void QSyntaxHighlighter::setCurrentBlockUserData(QTextBlockUserData
//      *data)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSyntaxHighlighter23setCurrentBlockUserDataEP18QTextBlockUserData(
    QSyntaxHighlighter *self,
    QTextBlockUserData *data) {
  self->setCurrentBlockUserData(data);
}

//  QTextBlockUserData *QSyntaxHighlighter::currentBlockUserData() const
extern "C" Q_DECL_EXPORT
QTextBlockUserData *ritual_ZNK18QSyntaxHighlighter20currentBlockUserDataEv(
    const QSyntaxHighlighter *self) {
  return self->currentBlockUserData();
}

//  QTextBlock QSyntaxHighlighter::currentBlock() const
extern "C" Q_DECL_EXPORT
QTextBlock *ritual_ZNK18QSyntaxHighlighter12currentBlockEv(
    const QSyntaxHighlighter *self) {
  return new QTextBlock(self->currentBlock());
}

//  a Python function taken by a CuteQSyntaxHighlighter, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSyntaxHighlighter(
    QSyntaxHighlighter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSyntaxHighlighter *>(self)->take(key, call);
}

//  the method list moc wrote for QSyntaxHighlighter, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSyntaxHighlighter() {
  return &QSyntaxHighlighter::staticMetaObject;
}

#endif  // !defined(QT_NO_SYNTAXHIGHLIGHTER)
