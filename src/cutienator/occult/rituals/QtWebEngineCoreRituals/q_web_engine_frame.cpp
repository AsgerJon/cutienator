//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebEngineCore/qwebengineframe.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-05: the header of Qt WebEngine 6.12.0 has
//  no std::nullptr_t overloads of runJavaScript and printToPdf (later
//  headers have them), so every system refused those rituals. Edited by
//  hand on 2026-12-08 (Qt's public API alone): they run Qt's public
//  runJavaScript(script, worldId) and printToPdf with an empty callback,
//  which run the same, in place of Qt's private runJavaScriptImpl and
//  printToPdfImpl.
//  Edited by hand on 2026-12-16: ritual_cute_frame_run_java_script and
//  ritual_cute_frame_print_to_pdf, at the end of the file, for
//  runJavaScript and printToPdf with a function of Python.
#include <QtWebEngineCore/qwebengineframe.h>
#include <QtWebEngineCore/qtwebenginecoreversion.h>
#include <functional>
#include <type_traits>
#include <utility>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qsize.h>
#include <QtQml/QtQml>
#include <QtQml/qjsvalue.h>
#include <QtCore/qlist.h>
#include <QtCore/QWeakPointer>
#include <QtWebEngineCore/QtWebEngineCore>
#include <memory>
#include <QtCore/qbytearray.h>
#include <QtCore/qvariant.h>

//  QWebEngineFrame::QWebEngineFrame()
extern "C" Q_DECL_EXPORT
QWebEngineFrame *ritual_ZN15QWebEngineFrameC1Ev() {
  return new QWebEngineFrame();
}

//  QWebEngineFrame::QWebEngineFrame(const QWebEngineFrame &other)
extern "C" Q_DECL_EXPORT
QWebEngineFrame *ritual_ZN15QWebEngineFrameC1ERKS_(
    const QWebEngineFrame *other) {
  return new QWebEngineFrame(*other);
}

//  QWebEngineFrame &QWebEngineFrame::operator=(const QWebEngineFrame &other)
extern "C" Q_DECL_EXPORT
QWebEngineFrame *ritual_ZN15QWebEngineFrameaSERKS_(
    QWebEngineFrame *self,
    const QWebEngineFrame *other) {
  return &(self->operator=(*other));
}

//  QWebEngineFrame::QWebEngineFrame(QWebEngineFrame &&other)
extern "C" Q_DECL_EXPORT
QWebEngineFrame *ritual_ZN15QWebEngineFrameC1EOS_(QWebEngineFrame *other) {
  return new QWebEngineFrame(std::move(*other));
}

//  QWebEngineFrame &QWebEngineFrame::operator=(QWebEngineFrame &&other)
extern "C" Q_DECL_EXPORT
QWebEngineFrame *ritual_ZN15QWebEngineFrameaSEOS_(
    QWebEngineFrame *self,
    QWebEngineFrame *other) {
  return &(self->operator=(std::move(*other)));
}

//  QWebEngineFrame::~QWebEngineFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWebEngineFrameD1Ev(QWebEngineFrame *self) {
  delete self;
}

//  bool QWebEngineFrame::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QWebEngineFrame7isValidEv(const QWebEngineFrame *self) {
  return self->isValid();
}

//  QString QWebEngineFrame::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QWebEngineFrame4nameEv(const QWebEngineFrame *self) {
  return new QString(self->name());
}

//  QString QWebEngineFrame::htmlName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QWebEngineFrame8htmlNameEv(
    const QWebEngineFrame *self) {
  return new QString(self->htmlName());
}

//  QList<QWebEngineFrame> QWebEngineFrame::children() const
extern "C" Q_DECL_EXPORT
QList<QWebEngineFrame> *ritual_ZNK15QWebEngineFrame8childrenEv(
    const QWebEngineFrame *self) {
  return new QList<QWebEngineFrame>(self->children());
}

//  QUrl QWebEngineFrame::url() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK15QWebEngineFrame3urlEv(const QWebEngineFrame *self) {
  return new QUrl(self->url());
}

//  QSizeF QWebEngineFrame::size() const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK15QWebEngineFrame4sizeEv(const QWebEngineFrame *self) {
  return new QSizeF(self->size());
}

//  bool QWebEngineFrame::isMainFrame() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QWebEngineFrame11isMainFrameEv(
    const QWebEngineFrame *self) {
  return self->isMainFrame();
}

//  void QWebEngineFrame::runJavaScript(const QString &script, quint32
//      worldId)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWebEngineFrame13runJavaScriptERK7QStringj(
    QWebEngineFrame *self,
    const QString *script,
    quint32 worldId) {
  self->runJavaScript(*script, worldId);
}

#if QT_DEPRECATED_SINCE(6, 10)
//  void QWebEngineFrame::runJavaScript(const QString &script, const QJSValue
//      &callback)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWebEngineFrame13runJavaScriptERK7QStringRK8QJSValue(
    QWebEngineFrame *self,
    const QString *script,
    const QJSValue *callback) {
  self->runJavaScript(*script, *callback);
}
#endif  // QT_DEPRECATED_SINCE(6, 10)

#if QT_DEPRECATED_SINCE(6, 10)
//  void QWebEngineFrame::runJavaScript(const QString &script, quint32
//      worldId, const QJSValue &callback)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWebEngineFrame13runJavaScriptERK7QStringjRK8QJSValue(
    QWebEngineFrame *self,
    const QString *script,
    quint32 worldId,
    const QJSValue *callback) {
  self->runJavaScript(*script, worldId, *callback);
}
#endif  // QT_DEPRECATED_SINCE(6, 10)

//  void QWebEngineFrame::printToPdf(const QString &filePath)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWebEngineFrame10printToPdfERK7QString(
    QWebEngineFrame *self,
    const QString *filePath) {
  self->printToPdf(*filePath);
}

//  void QWebEngineFrame::printToPdf(const std::function<void (const
//      QByteArray &)> &callback)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWebEngineFrame10printToPdfERKSt8functionIFvRK10QByteArrayEE(
    QWebEngineFrame *self,
    const std::function<void (const QByteArray &)> *callback) {
  self->printToPdf(*callback);
}

#if QT_DEPRECATED_SINCE(6, 10)
//  void QWebEngineFrame::printToPdf(const QJSValue &callback)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWebEngineFrame10printToPdfERK8QJSValue(
    QWebEngineFrame *self,
    const QJSValue *callback) {
  self->printToPdf(*callback);
}
#endif  // QT_DEPRECATED_SINCE(6, 10)

//  bool operator==(const QWebEngineFrame &lhs, const QWebEngineFrame &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK15QWebEngineFrameS1_(
    const QWebEngineFrame *lhs,
    const QWebEngineFrame *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QWebEngineFrame &lhs, const QWebEngineFrame &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK15QWebEngineFrameS1_(
    const QWebEngineFrame *lhs,
    const QWebEngineFrame *rhs) {
  return operator!=(*lhs, *rhs);
}



//  QList<QWebEngineFrame>::QList()
extern "C" Q_DECL_EXPORT
QList<QWebEngineFrame> *ritual_list_make_QWebEngineFrame() {
  return new QList<QWebEngineFrame>();
}

//  void QList<QWebEngineFrame>::append(const QWebEngineFrame &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QWebEngineFrame(
    QList<QWebEngineFrame> *self,
    const QWebEngineFrame *element) {
  self->append(*element);
}

//  qsizetype QList<QWebEngineFrame>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QWebEngineFrame(
    const QList<QWebEngineFrame> *self) {
  return self->size();
}

//  const QWebEngineFrame &QList<QWebEngineFrame>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QWebEngineFrame *ritual_list_at_QWebEngineFrame(
    const QList<QWebEngineFrame> *self,
    long long index) {
  return new QWebEngineFrame(self->at(index));
}

//  QList<QWebEngineFrame>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QWebEngineFrame(QList<QWebEngineFrame> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.



//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_DEPRECATED_SINCE(6, 15)
//  void QWebEngineFrame::runJavaScript(const QString &script, std::nullptr_t
//      a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWebEngineFrame13runJavaScriptERK7QStringDn(
    QWebEngineFrame *self,
    const QString *script) {
  //  Qt's own inline body of this overload (edited by hand on
  //  2026-12-05: the header of 6.12.0 lacks the overload), less its
  //  private call: Qt's public runJavaScript without a callback runs the
  //  same (by hand on 2026-12-08: runJavaScriptImpl is private).
  self->runJavaScript(*script, quint32(0));
}
#endif  // QT_DEPRECATED_SINCE(6, 15)

#if QT_DEPRECATED_SINCE(6, 15)
//  void QWebEngineFrame::runJavaScript(const QString &script, quint32
//      worldId, std::nullptr_t a2)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWebEngineFrame13runJavaScriptERK7QStringjDn(
    QWebEngineFrame *self,
    const QString *script,
    quint32 worldId) {
  //  Qt's own inline body of this overload (edited by hand on
  //  2026-12-05: the header of 6.12.0 lacks the overload), less its
  //  private call: Qt's public runJavaScript without a callback runs the
  //  same (by hand on 2026-12-08: runJavaScriptImpl is private).
  self->runJavaScript(*script, worldId);
}
#endif  // QT_DEPRECATED_SINCE(6, 15)

#if QT_DEPRECATED_SINCE(6, 12)
//  Edited by hand on 2026-12-05, and on 2026-12-08 (Qt's public API
//  alone): Qt's own inline body of printToPdf(std::nullptr_t) is its
//  private printToPdfImpl, with no callback; an empty std::function
//  given to Qt's public printToPdf means the same, and the header of
//  6.12.0 has that alone.
//  void QWebEngineFrame::printToPdf(std::nullptr_t a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWebEngineFrame10printToPdfEDn(QWebEngineFrame *self) {
  self->printToPdf(std::function<void (const QByteArray &)>());
}
#endif  // QT_DEPRECATED_SINCE(6, 12)


//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebEngineFrame, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebEngineFrame() {
  return new QMetaType(QMetaType::fromType<QWebEngineFrame>());
}

//  the meta-object moc wrote for QWebEngineFrame, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWebEngineFrame() {
  return &QWebEngineFrame::staticMetaObject;
}

//  the QMetaType of QList<QWebEngineFrame>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QWebEngineFrame() {
  return new QMetaType(QMetaType::fromType<QList<QWebEngineFrame>>());
}

//  the QMetaSequence of QList<QWebEngineFrame>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QWebEngineFrame() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QWebEngineFrame>>());
}

//  Written by hand on 2026-12-16 (P134), for 'runJavaScript' and
//  'printToPdf' of QWebEngineFrame with a function of Python:
//  the callback is a functor of C++ around two functions of C that Python
//  hands over. Qt calling a copy of it calls 'call' with 'key' and the
//  address of the result. Qt keeps the functor until the answer comes, and
//  Python its function as long: 'drop' is called with 'key' when the last
//  copy goes; the shared pointer counts the copies.
template <typename Result>
static std::function<void (const Result &)> cuteFrameCallback(
    void (*call)(void *, const void *),
    void (*drop)(void *),
    void *key) {
  std::shared_ptr<void> held(key, drop);
  return [call, held](const Result &result) { call(held.get(), &result); };
}

//  void QWebEngineFrame::runJavaScript(const QString &script, quint32
//      worldId, Functor &&resultCallback), Qt's public function template
extern "C" Q_DECL_EXPORT
void ritual_cute_frame_run_java_script(
    QWebEngineFrame *self,
    const QString *script,
    quint32 worldId,
    void (*call)(void *, const void *),
    void (*drop)(void *),
    void *key) {
  self->runJavaScript(
      *script, worldId, cuteFrameCallback<QVariant>(call, drop, key));
}

//  void QWebEngineFrame::printToPdf(Functor &&resultCallback), Qt's public
//      function template
extern "C" Q_DECL_EXPORT
void ritual_cute_frame_print_to_pdf(
    QWebEngineFrame *self,
    void (*call)(void *, const void *),
    void (*drop)(void *),
    void *key) {
  self->printToPdf(cuteFrameCallback<QByteArray>(call, drop, key));
}
