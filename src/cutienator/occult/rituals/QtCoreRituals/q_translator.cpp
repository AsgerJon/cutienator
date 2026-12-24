//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qtranslator.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQTranslator', 'CutePlacedQTranslator',
//  'ritual_cute_placed_size_QTranslator', 'ritual_cute_place_QTranslator',
//  written by hand on 2026-12-24, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Edited by hand on 2026-12-15:
//  ritual_cute_translator_load_data added at the end, with the member
//  'cuteWords' of CuteQTranslator and two includes, for the words of a
//  translation that are in memory of Python. And on 2026-12-22: 'translate'
//  of CuteQTranslator gives no text, 'QString()', where the function of
//  Python has none.
#include <new>
#include <QtCore/qglobal.h>
#if !defined(QT_NO_TRANSLATION)
#include <QtCore/qtranslator.h>
#include <QtCore/qstring.h>
#include <QtCore/qlocale.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qbytearray.h>
#include <cstring>
#include <memory>

//  A QTranslator that Python can take functions over in. Every QTranslator
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_TRANSLATION)
typedef QString * (*CuteQTranslatorCall0)(const void *, const char *, const char *, const char *, int, int *);
#endif  // !defined(QT_NO_TRANSLATION)
#if !defined(QT_NO_TRANSLATION)
typedef bool (*CuteQTranslatorCall1)(const void *, int *);
#endif  // !defined(QT_NO_TRANSLATION)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTranslatorCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTranslatorCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTranslatorCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTranslatorCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTranslatorCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTranslatorCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTranslatorCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQTranslator : public QTranslator {
public:
  using QTranslator::QTranslator;
  void *taken[9] = {};
  //  By hand: the words loaded last from memory of Python; see
  //  ritual_cute_translator_load_data.
  std::shared_ptr<QByteArray> cuteWords;

  bool take(const char *key, void *call) {
#if !defined(QT_NO_TRANSLATION)
    if (!std::strcmp(key, "_ZNK11QTranslator9translateEPKcS1_S1_i")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_TRANSLATION)
#if !defined(QT_NO_TRANSLATION)
    if (!std::strcmp(key, "_ZNK11QTranslator7isEmptyEv")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_TRANSLATION)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_TRANSLATION)
  //  QString QTranslator::translate(const char *context, const char
  //      *sourceText, const char *disambiguation, int n) const
  QString translate(
      const char *context,
      const char *sourceText,
      const char *disambiguation,
      int n) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTranslatorCall0 cuteCall = reinterpret_cast<CuteQTranslatorCall0>(taken[0]);
      QString * cuteGiven = cuteCall(this, context, sourceText, disambiguation, n, &cuteHandled);
      if (cuteHandled && !cuteGiven) return QString();
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QTranslator::translate(context, sourceText, disambiguation, n);
  }
#endif  // !defined(QT_NO_TRANSLATION)

#if !defined(QT_NO_TRANSLATION)
  //  bool QTranslator::isEmpty() const
  bool isEmpty() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQTranslatorCall1 cuteCall = reinterpret_cast<CuteQTranslatorCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTranslator::isEmpty();
  }
#endif  // !defined(QT_NO_TRANSLATION)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQTranslatorCall2 cuteCall = reinterpret_cast<CuteQTranslatorCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQTranslatorCall3 cuteCall = reinterpret_cast<CuteQTranslatorCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQTranslatorCall4 cuteCall = reinterpret_cast<CuteQTranslatorCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQTranslatorCall5 cuteCall = reinterpret_cast<CuteQTranslatorCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQTranslatorCall6 cuteCall = reinterpret_cast<CuteQTranslatorCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQTranslatorCall7 cuteCall = reinterpret_cast<CuteQTranslatorCall7>(taken[7]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQTranslatorCall8 cuteCall = reinterpret_cast<CuteQTranslatorCall8>(taken[8]);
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
    return QTranslator::metaObject();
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
    return QTranslator::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QTranslator::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QTranslator10metaObjectEv(
    const QTranslator *self) {
  return self->metaObject();
}

//  void *QTranslator::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QTranslator11qt_metacastEPKc(
    QTranslator *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QTranslator::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QTranslator11qt_metacallEN11QMetaObject4CallEiPPv(
    QTranslator *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QTranslator::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QTranslator2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QTranslator::tr(s, c, n));
}

//  QTranslator::QTranslator(QObject *parent)
extern "C" Q_DECL_EXPORT
QTranslator *ritual_ZN11QTranslatorC1EP7QObject(QObject *parent) {
  return new CuteQTranslator(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQTranslator final : public CuteQTranslator {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQTranslator(CuteEnd end)
      : CuteQTranslator(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQTranslator() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QTranslator(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQTranslator));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QTranslator *ritual_cute_place_QTranslator(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQTranslator(
      reinterpret_cast<CutePlacedQTranslator::CuteEnd>(end));
}

//  QTranslator::~QTranslator()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTranslatorD1Ev(QTranslator *self) {
  delete self;
}

//  QString QTranslator::translate(const char *context, const char
//      *sourceText, const char *disambiguation, int n) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QTranslator9translateEPKcS1_S1_i(
    const QTranslator *self,
    const char *context,
    const char *sourceText,
    const char *disambiguation,
    int n) {
  return new QString(
      self->translate(
          context,
          sourceText,
          disambiguation,
          n));
}

//  bool QTranslator::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QTranslator7isEmptyEv(const QTranslator *self) {
  return self->isEmpty();
}

//  QString QTranslator::language() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QTranslator8languageEv(const QTranslator *self) {
  return new QString(self->language());
}

//  QString QTranslator::filePath() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QTranslator8filePathEv(const QTranslator *self) {
  return new QString(self->filePath());
}

//  bool QTranslator::load(const QString &filename, const QString &directory,
//      const QString &search_delimiters, const QString &suffix)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QTranslator4loadERK7QStringS2_S2_S2_(
    QTranslator *self,
    const QString *filename,
    const QString *directory,
    const QString *search_delimiters,
    const QString *suffix) {
  return self->load(*filename, *directory, *search_delimiters, *suffix);
}

//  bool QTranslator::load(const QLocale &locale, const QString &filename,
//      const QString &prefix, const QString &directory, const QString
//      &suffix)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QTranslator4loadERK7QLocaleRK7QStringS5_S5_S5_(
    QTranslator *self,
    const QLocale *locale,
    const QString *filename,
    const QString *prefix,
    const QString *directory,
    const QString *suffix) {
  return self->load(*locale, *filename, *prefix, *directory, *suffix);
}

//  bool QTranslator::load(const uchar *data, int len, const QString
//      &directory)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QTranslator4loadEPKhiRK7QString(
    QTranslator *self,
    const uchar *data,
    int len,
    const QString *directory) {
  return self->load(data, len, *directory);
}



//  a Python function taken by a CuteQTranslator, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTranslator(
    QTranslator *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTranslator *>(self)->take(key, call);
}

//  the method list moc wrote for QTranslator, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QTranslator() {
  return &QTranslator::staticMetaObject;
}

//  bool QTranslator::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QTranslator7isEmptyEv(const QTranslator *self) {
  return self->QTranslator::isEmpty();
}

#endif  // !defined(QT_NO_TRANSLATION)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_TRANSLATION)
#include <QtCore/qlist.h>

//  QList<QTranslator *>::QList()
extern "C" Q_DECL_EXPORT
QList<QTranslator *> *ritual_list_make_QTranslator_ptr() {
  return new QList<QTranslator *>();
}

//  void QList<QTranslator *>::append(const QTranslator * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTranslator_ptr(
    QList<QTranslator *> *self,
    QTranslator *element) {
  self->append(element);
}

//  qsizetype QList<QTranslator *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTranslator_ptr(
    const QList<QTranslator *> *self) {
  return self->size();
}

//  const QTranslator * &QList<QTranslator *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QTranslator *ritual_list_at_QTranslator_ptr(
    const QList<QTranslator *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QTranslator *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTranslator_ptr(QList<QTranslator *> *self) {
  delete self;
}

#endif  // !defined(QT_NO_TRANSLATION)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_TRANSLATION)

//  QString QTranslator::translate(const char *context, const char
//      *sourceText, const char *disambiguation, int n) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK11QTranslator9translateEPKcS1_S1_i(
    const QTranslator *self,
    const char *context,
    const char *sourceText,
    const char *disambiguation,
    int n) {
  return new QString(
      self->QTranslator::translate(
          context,
          sourceText,
          disambiguation,
          n));
}

//  the QMetaType of QList<QTranslator *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTranslator_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QTranslator *>>());
}

//  the QMetaSequence of QList<QTranslator *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTranslator_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTranslator *>>());
}

//  Added by hand on 2026-12-15:
//  bool QTranslator::load(const uchar *data, int len, const QString
//      &directory)
//  Qt copies nothing and reads the words where they are for as long as the
//  QTranslator lives, which may be longer than the memory of Python they are
//  in. So they are copied here, and the copy goes with the QTranslator: it
//  is let go of as 'destroyed' has been emitted, when the application asks
//  the QTranslator no more, or once other words are loaded.
extern "C" Q_DECL_EXPORT
bool ritual_cute_translator_load_data(
    QTranslator *self,
    const uchar *data,
    int len,
    const QString *directory) {
  if (!data || len < 0) {
    return self->load(data, len, *directory);
  }
  const QByteArray words(reinterpret_cast<const char *>(data), len);
  const bool loaded = self->load(
      reinterpret_cast<const uchar *>(words.constData()), len, *directory);
  auto *ours = dynamic_cast<CuteQTranslator *>(self);
  if (ours && ours->cuteWords) {
    *ours->cuteWords = words;
    return loaded;
  }
  auto kept = std::make_shared<QByteArray>(words);
  if (ours) {
    ours->cuteWords = kept;
  }
  QObject::connect(self, &QObject::destroyed, [kept]() {});
  return loaded;
}

#endif  // !defined(QT_NO_TRANSLATION)
