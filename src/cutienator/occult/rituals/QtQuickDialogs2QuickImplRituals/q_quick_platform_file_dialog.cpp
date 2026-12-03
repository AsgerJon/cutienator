//  Written by dev_tooling.RitualGenerator from the records of QtQuickDialogs
//  2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickplatformfiledial
//  og_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/qtquickglobal.h>
#include <QtQuickDialogs2QuickImpl/qtquickdialogs2quickimplexports.h>
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickimplglobal_p.h>
#if QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickimplglobal_p.h>
#include <QtQuickDialogs2QuickImpl/QtQuickDialogs2QuickImpl>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickDialogs2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickplatformfiledialog_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QQuickPlatformFileDialog that Python can take functions over in. Every QQuickPlatformFileDialog
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQQuickPlatformFileDialogCall0)(const void *, int *);
typedef void (*CuteQQuickPlatformFileDialogCall1)(const void *, const QUrl *, int *);
typedef const QUrl * (*CuteQQuickPlatformFileDialogCall2)(const void *, int *);
typedef void (*CuteQQuickPlatformFileDialogCall3)(const void *, const QUrl *, int *);
typedef const QList<QUrl> * (*CuteQQuickPlatformFileDialogCall4)(const void *, int *);
typedef void (*CuteQQuickPlatformFileDialogCall5)(const void *, int *);
typedef void (*CuteQQuickPlatformFileDialogCall6)(const void *, const QString *, int *);
typedef QString * (*CuteQQuickPlatformFileDialogCall7)(const void *, int *);
typedef void (*CuteQQuickPlatformFileDialogCall8)(const void *, int *);
typedef bool (*CuteQQuickPlatformFileDialogCall9)(const void *, int, int, QWindow *, int *);
typedef void (*CuteQQuickPlatformFileDialogCall10)(const void *, int *);
typedef void (*CuteQQuickPlatformFileDialogCall11)(const void *, const QString *, int *);
typedef QString * (*CuteQQuickPlatformFileDialogCall12)(const void *, int *);
typedef bool (*CuteQQuickPlatformFileDialogCall13)(const void *, const QUrl *, int *);
typedef const QVariant * (*CuteQQuickPlatformFileDialogCall14)(const void *, int, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickPlatformFileDialogCall15)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickPlatformFileDialogCall16)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPlatformFileDialogCall17)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPlatformFileDialogCall18)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPlatformFileDialogCall19)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPlatformFileDialogCall20)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickPlatformFileDialogCall21)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickPlatformFileDialog : public QQuickPlatformFileDialog {
public:
  using QQuickPlatformFileDialog::QQuickPlatformFileDialog;
  void *taken[22] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK25QPlatformFileDialogHelper25defaultNameFilterDisablesEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN25QPlatformFileDialogHelper12setDirectoryERK4QUrl")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK25QPlatformFileDialogHelper9directoryEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN25QPlatformFileDialogHelper10selectFileERK4QUrl")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK25QPlatformFileDialogHelper13selectedFilesEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN25QPlatformFileDialogHelper9setFilterEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN25QPlatformFileDialogHelper16selectNameFilterERK7QString")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK25QPlatformFileDialogHelper18selectedNameFilterEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QPlatformDialogHelper4execEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QPlatformDialogHelper4showE6QFlagsIN2Qt10WindowTypeEENS1_14WindowModalityEP7QWindow")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN21QPlatformDialogHelper4hideEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN25QPlatformFileDialogHelper20selectMimeTypeFilterERK7QString")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK25QPlatformFileDialogHelper22selectedMimeTypeFilterEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK25QPlatformFileDialogHelper14isSupportedUrlERK4QUrl")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QPlatformDialogHelper9styleHintENS_9StyleHintE")) {
      taken[14] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QQuickPlatformFileDialog::defaultNameFilterDisables() const
  bool defaultNameFilterDisables() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall0 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickPlatformFileDialog::defaultNameFilterDisables();
  }

  //  void QQuickPlatformFileDialog::setDirectory(const QUrl &directory)
  void setDirectory(const QUrl &directory) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall1 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall1>(taken[1]);
      cuteCall(this, &directory, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickPlatformFileDialog::setDirectory(directory);
  }

  //  QUrl QQuickPlatformFileDialog::directory() const
  QUrl directory() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall2 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall2>(taken[2]);
      const QUrl * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickPlatformFileDialog::directory();
  }

  //  void QQuickPlatformFileDialog::selectFile(const QUrl &file)
  void selectFile(const QUrl &file) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall3 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall3>(taken[3]);
      cuteCall(this, &file, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickPlatformFileDialog::selectFile(file);
  }

  //  QList<QUrl> QQuickPlatformFileDialog::selectedFiles() const
  QList<QUrl> selectedFiles() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall4 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall4>(taken[4]);
      const QList<QUrl> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickPlatformFileDialog::selectedFiles();
  }

  //  void QQuickPlatformFileDialog::setFilter()
  void setFilter() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall5 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickPlatformFileDialog::setFilter();
  }

  //  void QQuickPlatformFileDialog::selectNameFilter(const QString
  //      &filter)
  void selectNameFilter(const QString &filter) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall6 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall6>(taken[6]);
      cuteCall(this, &filter, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickPlatformFileDialog::selectNameFilter(filter);
  }

  //  QString QQuickPlatformFileDialog::selectedNameFilter() const
  QString selectedNameFilter() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall7 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall7>(taken[7]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QQuickPlatformFileDialog::selectedNameFilter();
  }

  //  void QQuickPlatformFileDialog::exec()
  void exec() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall8 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall8>(taken[8]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickPlatformFileDialog::exec();
  }

  //  bool QQuickPlatformFileDialog::show(Qt::WindowFlags flags,
  //      Qt::WindowModality modality, QWindow *parent)
  bool show(
      Qt::WindowFlags flags,
      Qt::WindowModality modality,
      QWindow *parent) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall9 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, static_cast<int>(flags.toInt()), static_cast<int>(modality), parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickPlatformFileDialog::show(flags, modality, parent);
  }

  //  void QQuickPlatformFileDialog::hide()
  void hide() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall10 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall10>(taken[10]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickPlatformFileDialog::hide();
  }

  //  void QPlatformFileDialogHelper::selectMimeTypeFilter(const QString
  //      &filter)
  void selectMimeTypeFilter(const QString &filter) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall11 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall11>(taken[11]);
      cuteCall(this, &filter, &cuteHandled);
      if (cuteHandled) return;
    }
    QPlatformFileDialogHelper::selectMimeTypeFilter(filter);
  }

  //  QString QPlatformFileDialogHelper::selectedMimeTypeFilter() const
  QString selectedMimeTypeFilter() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall12 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall12>(taken[12]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QPlatformFileDialogHelper::selectedMimeTypeFilter();
  }

  //  bool QPlatformFileDialogHelper::isSupportedUrl(const QUrl &url) const
  bool isSupportedUrl(const QUrl &url) const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall13 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, &url, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPlatformFileDialogHelper::isSupportedUrl(url);
  }

  //  QVariant QPlatformDialogHelper::styleHint(StyleHint hint) const
  QVariant styleHint(QPlatformDialogHelper::StyleHint hint) const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall14 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall14>(taken[14]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(hint), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlatformDialogHelper::styleHint(hint);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall15 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall16 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall17 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall18 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall19 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall20 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall20>(taken[20]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQQuickPlatformFileDialogCall21 cuteCall = reinterpret_cast<CuteQQuickPlatformFileDialogCall21>(taken[21]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickPlatformFileDialog::metaObject();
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
    return QQuickPlatformFileDialog::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickPlatformFileDialog::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QQuickPlatformFileDialog10metaObjectEv(
    const QQuickPlatformFileDialog *self) {
  return self->metaObject();
}

//  void *QQuickPlatformFileDialog::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QQuickPlatformFileDialog11qt_metacastEPKc(
    QQuickPlatformFileDialog *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickPlatformFileDialog::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QQuickPlatformFileDialog11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickPlatformFileDialog *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickPlatformFileDialog::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QQuickPlatformFileDialog2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickPlatformFileDialog::tr(s, c, n));
}

//  QQuickPlatformFileDialog::QQuickPlatformFileDialog(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickPlatformFileDialog *ritual_ZN24QQuickPlatformFileDialogC1EP7QObject(
    QObject *parent) {
  return new CuteQQuickPlatformFileDialog(parent);
}

//  QQuickPlatformFileDialog::~QQuickPlatformFileDialog()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickPlatformFileDialogD1Ev(
    QQuickPlatformFileDialog *self) {
  delete self;
}

//  bool QQuickPlatformFileDialog::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QQuickPlatformFileDialog7isValidEv(
    const QQuickPlatformFileDialog *self) {
  return self->isValid();
}

//  bool QQuickPlatformFileDialog::defaultNameFilterDisables() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QQuickPlatformFileDialog25defaultNameFilterDisablesEv(
    const QQuickPlatformFileDialog *self) {
  return self->defaultNameFilterDisables();
}

//  void QQuickPlatformFileDialog::setDirectory(const QUrl &directory)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickPlatformFileDialog12setDirectoryERK4QUrl(
    QQuickPlatformFileDialog *self,
    const QUrl *directory) {
  self->setDirectory(*directory);
}

//  QUrl QQuickPlatformFileDialog::directory() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK24QQuickPlatformFileDialog9directoryEv(
    const QQuickPlatformFileDialog *self) {
  return new QUrl(self->directory());
}

//  void QQuickPlatformFileDialog::selectFile(const QUrl &file)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickPlatformFileDialog10selectFileERK4QUrl(
    QQuickPlatformFileDialog *self,
    const QUrl *file) {
  self->selectFile(*file);
}

//  QList<QUrl> QQuickPlatformFileDialog::selectedFiles() const
extern "C" Q_DECL_EXPORT
QList<QUrl> *ritual_ZNK24QQuickPlatformFileDialog13selectedFilesEv(
    const QQuickPlatformFileDialog *self) {
  return new QList<QUrl>(self->selectedFiles());
}

//  void QQuickPlatformFileDialog::setFilter()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickPlatformFileDialog9setFilterEv(
    QQuickPlatformFileDialog *self) {
  self->setFilter();
}

//  void QQuickPlatformFileDialog::selectNameFilter(const QString &filter)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickPlatformFileDialog16selectNameFilterERK7QString(
    QQuickPlatformFileDialog *self,
    const QString *filter) {
  self->selectNameFilter(*filter);
}

//  QString QQuickPlatformFileDialog::selectedNameFilter() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK24QQuickPlatformFileDialog18selectedNameFilterEv(
    const QQuickPlatformFileDialog *self) {
  return new QString(self->selectedNameFilter());
}

//  void QQuickPlatformFileDialog::exec()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickPlatformFileDialog4execEv(
    QQuickPlatformFileDialog *self) {
  self->exec();
}

//  bool QQuickPlatformFileDialog::show(Qt::WindowFlags flags,
//      Qt::WindowModality modality, QWindow *parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QQuickPlatformFileDialog4showE6QFlagsIN2Qt10WindowTypeEENS1_14WindowModalityEP7QWindow(
    QQuickPlatformFileDialog *self,
    int flags,
    Qt::WindowModality modality,
    QWindow *parent) {
  return self->show(
      QFlags<Qt::WindowType>::fromInt(flags),
      modality,
      parent);
}

//  void QQuickPlatformFileDialog::hide()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickPlatformFileDialog4hideEv(
    QQuickPlatformFileDialog *self) {
  self->hide();
}

//  QQuickFileDialogImpl *QQuickPlatformFileDialog::dialog() const
extern "C" Q_DECL_EXPORT
QQuickFileDialogImpl *ritual_ZNK24QQuickPlatformFileDialog6dialogEv(
    const QQuickPlatformFileDialog *self) {
  return self->dialog();
}

//  a Python function taken by a CuteQQuickPlatformFileDialog, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickPlatformFileDialog(
    QQuickPlatformFileDialog *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickPlatformFileDialog *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickPlatformFileDialog, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickPlatformFileDialog() {
  return &QQuickPlatformFileDialog::staticMetaObject;
}

//  bool QQuickPlatformFileDialog::defaultNameFilterDisables() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK24QQuickPlatformFileDialog25defaultNameFilterDisablesEv(
    const QQuickPlatformFileDialog *self) {
  return self->QQuickPlatformFileDialog::defaultNameFilterDisables();
}

//  void QQuickPlatformFileDialog::setDirectory(const QUrl &directory)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QQuickPlatformFileDialog12setDirectoryERK4QUrl(
    QQuickPlatformFileDialog *self,
    const QUrl *directory) {
  self->QQuickPlatformFileDialog::setDirectory(*directory);
}

//  QUrl QQuickPlatformFileDialog::directory() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_own_ZNK24QQuickPlatformFileDialog9directoryEv(
    const QQuickPlatformFileDialog *self) {
  return new QUrl(self->QQuickPlatformFileDialog::directory());
}

//  void QQuickPlatformFileDialog::selectFile(const QUrl &file)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QQuickPlatformFileDialog10selectFileERK4QUrl(
    QQuickPlatformFileDialog *self,
    const QUrl *file) {
  self->QQuickPlatformFileDialog::selectFile(*file);
}

//  void QQuickPlatformFileDialog::setFilter()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QQuickPlatformFileDialog9setFilterEv(
    QQuickPlatformFileDialog *self) {
  self->QQuickPlatformFileDialog::setFilter();
}

//  void QQuickPlatformFileDialog::selectNameFilter(const QString &filter)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QQuickPlatformFileDialog16selectNameFilterERK7QString(
    QQuickPlatformFileDialog *self,
    const QString *filter) {
  self->QQuickPlatformFileDialog::selectNameFilter(*filter);
}

//  QString QQuickPlatformFileDialog::selectedNameFilter() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK24QQuickPlatformFileDialog18selectedNameFilterEv(
    const QQuickPlatformFileDialog *self) {
  return new QString(self->QQuickPlatformFileDialog::selectedNameFilter());
}

//  void QQuickPlatformFileDialog::exec()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QQuickPlatformFileDialog4execEv(
    QQuickPlatformFileDialog *self) {
  self->QQuickPlatformFileDialog::exec();
}

//  bool QQuickPlatformFileDialog::show(Qt::WindowFlags flags,
//      Qt::WindowModality modality, QWindow *parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN24QQuickPlatformFileDialog4showE6QFlagsIN2Qt10WindowTypeEENS1_14WindowModalityEP7QWindow(
    QQuickPlatformFileDialog *self,
    int flags,
    Qt::WindowModality modality,
    QWindow *parent) {
  return self->QQuickPlatformFileDialog::show(
      QFlags<Qt::WindowType>::fromInt(flags),
      modality,
      parent);
}

//  void QQuickPlatformFileDialog::hide()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QQuickPlatformFileDialog4hideEv(
    QQuickPlatformFileDialog *self) {
  self->QQuickPlatformFileDialog::hide();
}

#endif  // QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)

//  reads the data member QQuickFileDialogImpl *
//      QQuickPlatformFileDialog::m_dialog
extern "C" Q_DECL_EXPORT
QQuickFileDialogImpl *ritual_get_24QQuickPlatformFileDialog8m_dialog(
    QQuickPlatformFileDialog *self) {
  return self->m_dialog;
}

//  writes the data member QQuickFileDialogImpl *
//      QQuickPlatformFileDialog::m_dialog
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickPlatformFileDialog8m_dialog(
    QQuickPlatformFileDialog *self,
    QQuickFileDialogImpl *value) {
  self->m_dialog = value;
}

//  reads the data member QString
//      QQuickPlatformFileDialog::m_pendingNameFilter
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QQuickPlatformFileDialog19m_pendingNameFilter(
    QQuickPlatformFileDialog *self) {
  return new QString(self->m_pendingNameFilter);
}

//  writes the data member QString
//      QQuickPlatformFileDialog::m_pendingNameFilter
extern "C" Q_DECL_EXPORT
void ritual_set_24QQuickPlatformFileDialog19m_pendingNameFilter(
    QQuickPlatformFileDialog *self,
    const QString *value) {
  self->m_pendingNameFilter = *value;
}

#endif  // QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)

//  QList<QUrl> QQuickPlatformFileDialog::selectedFiles() const
extern "C" Q_DECL_EXPORT
QList<QUrl> *ritual_own_ZNK24QQuickPlatformFileDialog13selectedFilesEv(
    const QQuickPlatformFileDialog *self) {
  return new QList<QUrl>(self->QQuickPlatformFileDialog::selectedFiles());
}

#endif  // QT_CONFIG(quick_listview) && QT_CONFIG(quick_draganddrop)
