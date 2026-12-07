//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformdialoghelper.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformdialoghelper.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/QSharedPointer>

//  QFontDialogOptions::QFontDialogOptions(QFontDialogOptionsPrivate *dd)
extern "C" Q_DECL_EXPORT
QFontDialogOptions *ritual_ZN18QFontDialogOptionsC1EP25QFontDialogOptionsPrivate(
    QFontDialogOptionsPrivate *dd) {
  return new QFontDialogOptions(dd);
}

//  QFontDialogOptions::~QFontDialogOptions()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFontDialogOptionsD1Ev(QFontDialogOptions *self) {
  delete self;
}

//  QSharedPointer<QFontDialogOptions> QFontDialogOptions::create()
extern "C" Q_DECL_EXPORT
QSharedPointer<QFontDialogOptions> *ritual_ZN18QFontDialogOptions6createEv() {
  return new QSharedPointer<QFontDialogOptions>(
      QFontDialogOptions::create());
}

//  QSharedPointer<QFontDialogOptions> QFontDialogOptions::clone() const
extern "C" Q_DECL_EXPORT
QSharedPointer<QFontDialogOptions> *ritual_ZNK18QFontDialogOptions5cloneEv(
    const QFontDialogOptions *self) {
  return new QSharedPointer<QFontDialogOptions>(self->clone());
}

//  QString QFontDialogOptions::windowTitle() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QFontDialogOptions11windowTitleEv(
    const QFontDialogOptions *self) {
  return new QString(self->windowTitle());
}

//  void QFontDialogOptions::setWindowTitle(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFontDialogOptions14setWindowTitleERK7QString(
    QFontDialogOptions *self,
    const QString *a0) {
  self->setWindowTitle(*a0);
}

//  void QFontDialogOptions::setOption(FontDialogOption option, bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFontDialogOptions9setOptionENS_16FontDialogOptionEb(
    QFontDialogOptions *self,
    QFontDialogOptions::FontDialogOption option,
    bool on) {
  self->setOption(option, on);
}

//  bool QFontDialogOptions::testOption(FontDialogOption option) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QFontDialogOptions10testOptionENS_16FontDialogOptionE(
    const QFontDialogOptions *self,
    QFontDialogOptions::FontDialogOption option) {
  return self->testOption(option);
}

//  void QFontDialogOptions::setOptions(FontDialogOptions options)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFontDialogOptions10setOptionsE6QFlagsINS_16FontDialogOptionEE(
    QFontDialogOptions *self,
    int options) {
  self->setOptions(
      QFlags<QFontDialogOptions::FontDialogOption>::fromInt(options));
}

//  FontDialogOptions QFontDialogOptions::options() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QFontDialogOptions7optionsEv(
    const QFontDialogOptions *self) {
  return static_cast<int>(self->options().toInt());
}

//  a QSharedPointer<QFontDialogOptions> a ritual of QFontDialogOptions gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QFontDialogOptions__QSharedPointer_QFontDialogOptions(
    QSharedPointer<QFontDialogOptions> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QFontDialogOptionsPrivate * QFontDialogOptions::d
extern "C" Q_DECL_EXPORT
QFontDialogOptionsPrivate *ritual_get_18QFontDialogOptions1d(
    QFontDialogOptions *self) {
  return self->d;
}

//  writes the data member QFontDialogOptionsPrivate * QFontDialogOptions::d
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogOptions1d(
    QFontDialogOptions *self,
    QFontDialogOptionsPrivate *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  a QSharedPointer<QFontDialogOptions> Python holds (get)
extern "C" Q_DECL_EXPORT
QFontDialogOptions *ritual_get_QFontDialogOptions__qsp_QFontDialogOptions(
    QSharedPointer<QFontDialogOptions> *self) {
  return self->get();
}

//  a QSharedPointer<QFontDialogOptions> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QFontDialogOptions> *ritual_share_QFontDialogOptions__qsp_QFontDialogOptions(
    QFontDialogOptions *self) {
  return new QSharedPointer<QFontDialogOptions>(self);
}

//  a QSharedPointer<QFontDialogOptions> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QFontDialogOptions__qsp_QFontDialogOptions(
    QSharedPointer<QFontDialogOptions> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFontDialogOptions, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFontDialogOptions() {
  return new QMetaType(QMetaType::fromType<QFontDialogOptions>());
}

//  the meta-object moc wrote for QFontDialogOptions, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QFontDialogOptions() {
  return &QFontDialogOptions::staticMetaObject;
}
