//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebEngineCore/qwebengineframe.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-05: the header of Qt WebEngine 6.12.0 has
//  no std::nullptr_t overloads of runJavaScript and printToPdf and no
//  printToPdfImpl (later headers have them), so every system refused
//  those 4 rituals. The two runJavaScript rituals now run Qt's own
//  inline body (runJavaScriptImpl with no callback), printToPdf(nullptr)
//  calls printToPdfImpl where the header has it, else printToPdf with an
//  empty callback, and printToPdfImpl is compiled only where the header
//  of Qt WebEngine is newer than 6.12.0.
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

//  void QWebEngineFrame::runJavaScriptImpl(const QString &scriptSource,
//      quint32 worldId, QtPrivate::QSlotObjectBase *callback)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWebEngineFrame17runJavaScriptImplERK7QStringjPN9QtPrivate15QSlotObjectBaseE(
    QWebEngineFrame *self,
    const QString *scriptSource,
    quint32 worldId,
    QtPrivate::QSlotObjectBase *callback) {
  self->runJavaScriptImpl(*scriptSource, worldId, callback);
}

//  QWebEngineFrame::QWebEngineFrame(QWeakPointer<QtWebEngineCore::WebContent
//      sAdapter> adapter, quint64 id)
extern "C" Q_DECL_EXPORT
QWebEngineFrame *ritual_ZN15QWebEngineFrameC1E12QWeakPointerIN15QtWebEngineCore18WebContentsAdapterEEy(
    const QWeakPointer<QtWebEngineCore::WebContentsAdapter> *adapter,
    quint64 id) {
  return new QWebEngineFrame(*adapter, id);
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

//  reads the data member quint64 QWebEngineFrame::m_id
extern "C" Q_DECL_EXPORT
quint64 ritual_get_15QWebEngineFrame4m_id(QWebEngineFrame *self) {
  return self->m_id;
}

//  writes the data member quint64 QWebEngineFrame::m_id
extern "C" Q_DECL_EXPORT
void ritual_set_15QWebEngineFrame4m_id(
    QWebEngineFrame *self,
    quint64 value) {
  self->m_id = value;
}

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
  //  2026-12-05: the header of 6.12.0 lacks the overload).
  self->runJavaScriptImpl(*script, 0, nullptr);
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
  //  2026-12-05: the header of 6.12.0 lacks the overload).
  self->runJavaScriptImpl(*script, worldId, nullptr);
}
#endif  // QT_DEPRECATED_SINCE(6, 15)

#if QT_DEPRECATED_SINCE(6, 12)
//  Edited by hand on 2026-12-05: tells whether the header of Qt
//  WebEngine has QWebEngineFrame::printToPdfImpl (6.12.0 has not).
template <typename Frame, typename = void>
struct CuteFrameHasPrintToPdfImpl : std::false_type {};

template <typename Frame>
struct CuteFrameHasPrintToPdfImpl<
    Frame,
    std::void_t<decltype(std::declval<Frame &>().printToPdfImpl(nullptr))>>
    : std::true_type {};

//  Edited by hand on 2026-12-05: Qt's own inline body of
//  printToPdf(std::nullptr_t) is printToPdfImpl(nullptr), printing with
//  no callback. The header of 6.12.0 has neither, and there an empty
//  std::function is the callback that means the same.
template <typename Frame>
void cuteFramePrintToPdfNoCallback(Frame *self) {
  if constexpr (CuteFrameHasPrintToPdfImpl<Frame>::value) {
    self->printToPdfImpl(nullptr);
  } else {
    self->printToPdf(std::function<void (const QByteArray &)>());
  }
}

//  void QWebEngineFrame::printToPdf(std::nullptr_t a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWebEngineFrame10printToPdfEDn(QWebEngineFrame *self) {
  cuteFramePrintToPdfNoCallback(self);
}
#endif  // QT_DEPRECATED_SINCE(6, 12)

//  Edited by hand on 2026-12-05, a second time: Qt WebEngine 6.12.0 has
//  no printToPdfImpl. The first edit asked the version number of Qt
//  WebEngine, which passed on the runners of the four horsemen while
//  their header lacked the function. Now the compiler is asked whether
//  the header has it.
template <typename Frame, typename = void>
struct CuteFrameHasSlotPrintToPdf : std::false_type {};

template <typename Frame>
struct CuteFrameHasSlotPrintToPdf<
    Frame,
    std::void_t<decltype(std::declval<Frame &>().printToPdfImpl(
        std::declval<QtPrivate::QSlotObjectBase *>()))>>
    : std::true_type {};

//  Where the header has printToPdfImpl it is called. Where it has not,
//  the frame takes ownership of the slot object and calls it once with
//  the PDF as a QByteArray, as printToPdfImpl does; with no slot object
//  an empty std::function asks for no result.
template <typename Frame>
void cuteFramePrintToPdfSlot(
    Frame *self,
    QtPrivate::QSlotObjectBase *callback) {
  if constexpr (CuteFrameHasSlotPrintToPdf<Frame>::value) {
    self->printToPdfImpl(callback);
  } else {
    if (!callback) {
      self->printToPdf(std::function<void (const QByteArray &)>());
      return;
    }
    QtPrivate::SlotObjSharedPtr shared(
        QtPrivate::SlotObjUniquePtr{callback});
    self->printToPdf(std::function<void (const QByteArray &)>(
        [shared](const QByteArray &result) {
          void *args[] = {nullptr, const_cast<QByteArray *>(&result)};
          shared->call(nullptr, args);
        }));
  }
}

//  void QWebEngineFrame::printToPdfImpl(QtPrivate::QSlotObjectBase
//      *callback)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWebEngineFrame14printToPdfImplEPN9QtPrivate15QSlotObjectBaseE(
    QWebEngineFrame *self,
    QtPrivate::QSlotObjectBase *callback) {
  cuteFramePrintToPdfSlot(self, callback);
}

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
