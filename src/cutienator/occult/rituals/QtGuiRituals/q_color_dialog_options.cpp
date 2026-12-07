//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformdialoghelper.h, Qt 6.12.0. Edited by hand
//  on 2026-11-25: added by hand, rituals for functions the generator leaves
//  out: 2. Kept as it is when the generator runs again.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformdialoghelper.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/QSharedPointer>

//  QColorDialogOptions::QColorDialogOptions(QColorDialogOptionsPrivate *dd)
extern "C" Q_DECL_EXPORT
QColorDialogOptions *ritual_ZN19QColorDialogOptionsC1EP26QColorDialogOptionsPrivate(
    QColorDialogOptionsPrivate *dd) {
  return new QColorDialogOptions(dd);
}

//  QColorDialogOptions::~QColorDialogOptions()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QColorDialogOptionsD1Ev(QColorDialogOptions *self) {
  delete self;
}

//  QSharedPointer<QColorDialogOptions> QColorDialogOptions::create()
extern "C" Q_DECL_EXPORT
QSharedPointer<QColorDialogOptions> *ritual_ZN19QColorDialogOptions6createEv() {
  return new QSharedPointer<QColorDialogOptions>(
      QColorDialogOptions::create());
}

//  QSharedPointer<QColorDialogOptions> QColorDialogOptions::clone() const
extern "C" Q_DECL_EXPORT
QSharedPointer<QColorDialogOptions> *ritual_ZNK19QColorDialogOptions5cloneEv(
    const QColorDialogOptions *self) {
  return new QSharedPointer<QColorDialogOptions>(self->clone());
}

//  QString QColorDialogOptions::windowTitle() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QColorDialogOptions11windowTitleEv(
    const QColorDialogOptions *self) {
  return new QString(self->windowTitle());
}

//  void QColorDialogOptions::setWindowTitle(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QColorDialogOptions14setWindowTitleERK7QString(
    QColorDialogOptions *self,
    const QString *a0) {
  self->setWindowTitle(*a0);
}

//  void QColorDialogOptions::setOption(ColorDialogOption option, bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QColorDialogOptions9setOptionENS_17ColorDialogOptionEb(
    QColorDialogOptions *self,
    QColorDialogOptions::ColorDialogOption option,
    bool on) {
  self->setOption(option, on);
}

//  bool QColorDialogOptions::testOption(ColorDialogOption option) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QColorDialogOptions10testOptionENS_17ColorDialogOptionE(
    const QColorDialogOptions *self,
    QColorDialogOptions::ColorDialogOption option) {
  return self->testOption(option);
}

//  void QColorDialogOptions::setOptions(ColorDialogOptions options)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QColorDialogOptions10setOptionsE6QFlagsINS_17ColorDialogOptionEE(
    QColorDialogOptions *self,
    int options) {
  self->setOptions(
      QFlags<QColorDialogOptions::ColorDialogOption>::fromInt(options));
}

//  ColorDialogOptions QColorDialogOptions::options() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QColorDialogOptions7optionsEv(
    const QColorDialogOptions *self) {
  return static_cast<int>(self->options().toInt());
}

//  int QColorDialogOptions::customColorCount()
extern "C" Q_DECL_EXPORT
int ritual_ZN19QColorDialogOptions16customColorCountEv() {
  return QColorDialogOptions::customColorCount();
}

//  QRgb QColorDialogOptions::customColor(int index)
extern "C" Q_DECL_EXPORT
QRgb ritual_ZN19QColorDialogOptions11customColorEi(int index) {
  return QColorDialogOptions::customColor(index);
}

//  void QColorDialogOptions::setCustomColor(int index, QRgb color)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QColorDialogOptions14setCustomColorEij(
    int index,
    QRgb color) {
  QColorDialogOptions::setCustomColor(index, color);
}

//  QRgb QColorDialogOptions::standardColor(int index)
extern "C" Q_DECL_EXPORT
QRgb ritual_ZN19QColorDialogOptions13standardColorEi(int index) {
  return QColorDialogOptions::standardColor(index);
}

//  void QColorDialogOptions::setStandardColor(int index, QRgb color)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QColorDialogOptions16setStandardColorEij(
    int index,
    QRgb color) {
  QColorDialogOptions::setStandardColor(index, color);
}

//  a QSharedPointer<QColorDialogOptions> a ritual of QColorDialogOptions
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QColorDialogOptions__QSharedPointer_QColorDialogOptions(
    QSharedPointer<QColorDialogOptions> *self) {
  delete self;
}

//  static QRgb *QColorDialogOptions::customColors()
extern "C" Q_DECL_EXPORT
QRgb *ritual_ZN19QColorDialogOptions12customColorsEv() {
  return QColorDialogOptions::customColors();
}

//  static QRgb *QColorDialogOptions::standardColors()
extern "C" Q_DECL_EXPORT
QRgb *ritual_ZN19QColorDialogOptions14standardColorsEv() {
  return QColorDialogOptions::standardColors();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QColorDialogOptionsPrivate * QColorDialogOptions::d
extern "C" Q_DECL_EXPORT
QColorDialogOptionsPrivate *ritual_get_19QColorDialogOptions1d(
    QColorDialogOptions *self) {
  return self->d;
}

//  writes the data member QColorDialogOptionsPrivate *
//      QColorDialogOptions::d
extern "C" Q_DECL_EXPORT
void ritual_set_19QColorDialogOptions1d(
    QColorDialogOptions *self,
    QColorDialogOptionsPrivate *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QColorDialogOptions, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QColorDialogOptions() {
  return new QMetaType(QMetaType::fromType<QColorDialogOptions>());
}

//  the meta-object moc wrote for QColorDialogOptions, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QColorDialogOptions() {
  return &QColorDialogOptions::staticMetaObject;
}
