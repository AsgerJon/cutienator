//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/abstractdialoggui_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/abstractdialoggui_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QDesignerDialogGuiInterface that Python can take functions over in. Every QDesignerDialogGuiInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQDesignerDialogGuiInterfaceCall0)(const void *, QWidget *, int, int, const QString *, const QString *, int, int, int *);
typedef int (*CuteQDesignerDialogGuiInterfaceCall1)(const void *, QWidget *, int, int, const QString *, const QString *, const QString *, int, int, int *);
typedef int (*CuteQDesignerDialogGuiInterfaceCall2)(const void *, QWidget *, int, int, const QString *, const QString *, const QString *, const QString *, int, int, int *);
typedef QString * (*CuteQDesignerDialogGuiInterfaceCall3)(const void *, QWidget *, const QString *, const QString *, int, int *);
typedef QString * (*CuteQDesignerDialogGuiInterfaceCall4)(const void *, QWidget *, const QString *, const QString *, const QString *, QString *, int, int *);
typedef QString * (*CuteQDesignerDialogGuiInterfaceCall5)(const void *, QWidget *, const QString *, const QString *, const QString *, QString *, int, int *);
typedef const QList<QString> * (*CuteQDesignerDialogGuiInterfaceCall6)(const void *, QWidget *, const QString *, const QString *, const QString *, QString *, int, int *);
typedef const QList<QString> * (*CuteQDesignerDialogGuiInterfaceCall7)(const void *, QWidget *, const QString *, const QString *, const QString *, QString *, int, int *);
typedef QString * (*CuteQDesignerDialogGuiInterfaceCall8)(const void *, QWidget *, const QString *, const QString *, const QString *, QString *, int, int *);
class CuteQDesignerDialogGuiInterface : public QDesignerDialogGuiInterface {
public:
  using QDesignerDialogGuiInterface::QDesignerDialogGuiInterface;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN27QDesignerDialogGuiInterface7messageEP7QWidgetNS_7MessageEN11QMessageBox4IconERK7QStringS7_6QFlagsINS3_14StandardButtonEES9_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDesignerDialogGuiInterface7messageEP7QWidgetNS_7MessageEN11QMessageBox4IconERK7QStringS7_S7_6QFlagsINS3_14StandardButtonEES9_")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDesignerDialogGuiInterface7messageEP7QWidgetNS_7MessageEN11QMessageBox4IconERK7QStringS7_S7_S7_6QFlagsINS3_14StandardButtonEES9_")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDesignerDialogGuiInterface20getExistingDirectoryEP7QWidgetRK7QStringS4_6QFlagsIN11QFileDialog6OptionEE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDesignerDialogGuiInterface15getOpenFileNameEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsIN11QFileDialog6OptionEE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDesignerDialogGuiInterface20getOpenImageFileNameEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsIN11QFileDialog6OptionEE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDesignerDialogGuiInterface16getOpenFileNamesEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsIN11QFileDialog6OptionEE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDesignerDialogGuiInterface21getOpenImageFileNamesEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsIN11QFileDialog6OptionEE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDesignerDialogGuiInterface15getSaveFileNameEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsIN11QFileDialog6OptionEE")) {
      taken[8] = call;
      return true;
    }
    return false;
  }

  //  QMessageBox::StandardButton
  //      QDesignerDialogGuiInterface::message(QWidget *parent, Message
  //      context, QMessageBox::Icon icon, const QString &title, const
  //      QString &text, QMessageBox::StandardButtons buttons,
  //      QMessageBox::StandardButton defaultButton)
  QMessageBox::StandardButton message(
      QWidget *parent,
      QDesignerDialogGuiInterface::Message context,
      QMessageBox::Icon icon,
      const QString &title,
      const QString &text,
      QMessageBox::StandardButtons buttons,
      QMessageBox::StandardButton defaultButton) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDesignerDialogGuiInterfaceCall0 cuteCall = reinterpret_cast<CuteQDesignerDialogGuiInterfaceCall0>(taken[0]);
      int cuteGiven = cuteCall(this, parent, static_cast<int>(context), static_cast<int>(icon), &title, &text, static_cast<int>(buttons.toInt()), static_cast<int>(defaultButton), &cuteHandled);
      if (cuteHandled) return static_cast<QMessageBox::StandardButton>(cuteGiven);
    }
    return QMessageBox::StandardButton();
  }

  //  QMessageBox::StandardButton
  //      QDesignerDialogGuiInterface::message(QWidget *parent, Message
  //      context, QMessageBox::Icon icon, const QString &title, const
  //      QString &text, const QString &informativeText,
  //      QMessageBox::StandardButtons buttons, QMessageBox::StandardButton
  //      defaultButton)
  QMessageBox::StandardButton message(
      QWidget *parent,
      QDesignerDialogGuiInterface::Message context,
      QMessageBox::Icon icon,
      const QString &title,
      const QString &text,
      const QString &informativeText,
      QMessageBox::StandardButtons buttons,
      QMessageBox::StandardButton defaultButton) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDesignerDialogGuiInterfaceCall1 cuteCall = reinterpret_cast<CuteQDesignerDialogGuiInterfaceCall1>(taken[1]);
      int cuteGiven = cuteCall(this, parent, static_cast<int>(context), static_cast<int>(icon), &title, &text, &informativeText, static_cast<int>(buttons.toInt()), static_cast<int>(defaultButton), &cuteHandled);
      if (cuteHandled) return static_cast<QMessageBox::StandardButton>(cuteGiven);
    }
    return QMessageBox::StandardButton();
  }

  //  QMessageBox::StandardButton
  //      QDesignerDialogGuiInterface::message(QWidget *parent, Message
  //      context, QMessageBox::Icon icon, const QString &title, const
  //      QString &text, const QString &informativeText, const QString
  //      &detailedText, QMessageBox::StandardButtons buttons,
  //      QMessageBox::StandardButton defaultButton)
  QMessageBox::StandardButton message(
      QWidget *parent,
      QDesignerDialogGuiInterface::Message context,
      QMessageBox::Icon icon,
      const QString &title,
      const QString &text,
      const QString &informativeText,
      const QString &detailedText,
      QMessageBox::StandardButtons buttons,
      QMessageBox::StandardButton defaultButton) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDesignerDialogGuiInterfaceCall2 cuteCall = reinterpret_cast<CuteQDesignerDialogGuiInterfaceCall2>(taken[2]);
      int cuteGiven = cuteCall(this, parent, static_cast<int>(context), static_cast<int>(icon), &title, &text, &informativeText, &detailedText, static_cast<int>(buttons.toInt()), static_cast<int>(defaultButton), &cuteHandled);
      if (cuteHandled) return static_cast<QMessageBox::StandardButton>(cuteGiven);
    }
    return QMessageBox::StandardButton();
  }

  //  QString QDesignerDialogGuiInterface::getExistingDirectory(QWidget
  //      *parent, const QString &caption, const QString &dir,
  //      QFileDialog::Options options)
  QString getExistingDirectory(
      QWidget *parent,
      const QString &caption,
      const QString &dir,
      QFileDialog::Options options) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDesignerDialogGuiInterfaceCall3 cuteCall = reinterpret_cast<CuteQDesignerDialogGuiInterfaceCall3>(taken[3]);
      QString * cuteGiven = cuteCall(this, parent, &caption, &dir, static_cast<int>(options.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  QString QDesignerDialogGuiInterface::getOpenFileName(QWidget *parent,
  //      const QString &caption, const QString &dir, const QString
  //      &filter, QString *selectedFilter, QFileDialog::Options options)
  QString getOpenFileName(
      QWidget *parent,
      const QString &caption,
      const QString &dir,
      const QString &filter,
      QString *selectedFilter,
      QFileDialog::Options options) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDesignerDialogGuiInterfaceCall4 cuteCall = reinterpret_cast<CuteQDesignerDialogGuiInterfaceCall4>(taken[4]);
      QString * cuteGiven = cuteCall(this, parent, &caption, &dir, &filter, selectedFilter, static_cast<int>(options.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

  //  QString QDesignerDialogGuiInterface::getOpenImageFileName(QWidget
  //      *parent, const QString &caption, const QString &dir, const
  //      QString &filter, QString *selectedFilter, QFileDialog::Options
  //      options)
  QString getOpenImageFileName(
      QWidget *parent,
      const QString &caption,
      const QString &dir,
      const QString &filter,
      QString *selectedFilter,
      QFileDialog::Options options) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDesignerDialogGuiInterfaceCall5 cuteCall = reinterpret_cast<CuteQDesignerDialogGuiInterfaceCall5>(taken[5]);
      QString * cuteGiven = cuteCall(this, parent, &caption, &dir, &filter, selectedFilter, static_cast<int>(options.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QDesignerDialogGuiInterface::getOpenImageFileName(parent, caption, dir, filter, selectedFilter, options);
  }

  //  QStringList QDesignerDialogGuiInterface::getOpenFileNames(QWidget
  //      *parent, const QString &caption, const QString &dir, const
  //      QString &filter, QString *selectedFilter, QFileDialog::Options
  //      options)
  QStringList getOpenFileNames(
      QWidget *parent,
      const QString &caption,
      const QString &dir,
      const QString &filter,
      QString *selectedFilter,
      QFileDialog::Options options) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDesignerDialogGuiInterfaceCall6 cuteCall = reinterpret_cast<CuteQDesignerDialogGuiInterfaceCall6>(taken[6]);
      const QList<QString> * cuteGiven = cuteCall(this, parent, &caption, &dir, &filter, selectedFilter, static_cast<int>(options.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStringList();
  }

  //  QStringList
  //      QDesignerDialogGuiInterface::getOpenImageFileNames(QWidget
  //      *parent, const QString &caption, const QString &dir, const
  //      QString &filter, QString *selectedFilter, QFileDialog::Options
  //      options)
  QStringList getOpenImageFileNames(
      QWidget *parent,
      const QString &caption,
      const QString &dir,
      const QString &filter,
      QString *selectedFilter,
      QFileDialog::Options options) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDesignerDialogGuiInterfaceCall7 cuteCall = reinterpret_cast<CuteQDesignerDialogGuiInterfaceCall7>(taken[7]);
      const QList<QString> * cuteGiven = cuteCall(this, parent, &caption, &dir, &filter, selectedFilter, static_cast<int>(options.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDesignerDialogGuiInterface::getOpenImageFileNames(parent, caption, dir, filter, selectedFilter, options);
  }

  //  QString QDesignerDialogGuiInterface::getSaveFileName(QWidget *parent,
  //      const QString &caption, const QString &dir, const QString
  //      &filter, QString *selectedFilter, QFileDialog::Options options)
  QString getSaveFileName(
      QWidget *parent,
      const QString &caption,
      const QString &dir,
      const QString &filter,
      QString *selectedFilter,
      QFileDialog::Options options) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDesignerDialogGuiInterfaceCall8 cuteCall = reinterpret_cast<CuteQDesignerDialogGuiInterfaceCall8>(taken[8]);
      QString * cuteGiven = cuteCall(this, parent, &caption, &dir, &filter, selectedFilter, static_cast<int>(options.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }
};

//  QDesignerDialogGuiInterface::~QDesignerDialogGuiInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QDesignerDialogGuiInterfaceD1Ev(
    QDesignerDialogGuiInterface *self) {
  delete self;
}

//  QMessageBox::StandardButton QDesignerDialogGuiInterface::message(QWidget
//      *parent, Message context, QMessageBox::Icon icon, const QString
//      &title, const QString &text, QMessageBox::StandardButtons buttons,
//      QMessageBox::StandardButton defaultButton)
extern "C" Q_DECL_EXPORT
QMessageBox::StandardButton ritual_ZN27QDesignerDialogGuiInterface7messageEP7QWidgetNS_7MessageEN11QMessageBox4IconERK7QStringS7_6QFlagsINS3_14StandardButtonEES9_(
    QDesignerDialogGuiInterface *self,
    QWidget *parent,
    QDesignerDialogGuiInterface::Message context,
    QMessageBox::Icon icon,
    const QString *title,
    const QString *text,
    int buttons,
    QMessageBox::StandardButton defaultButton) {
  return self->message(
      parent,
      context,
      icon,
      *title,
      *text,
      QFlags<QMessageBox::StandardButton>::fromInt(buttons),
      defaultButton);
}

//  QMessageBox::StandardButton QDesignerDialogGuiInterface::message(QWidget
//      *parent, Message context, QMessageBox::Icon icon, const QString
//      &title, const QString &text, const QString &informativeText,
//      QMessageBox::StandardButtons buttons, QMessageBox::StandardButton
//      defaultButton)
extern "C" Q_DECL_EXPORT
QMessageBox::StandardButton ritual_ZN27QDesignerDialogGuiInterface7messageEP7QWidgetNS_7MessageEN11QMessageBox4IconERK7QStringS7_S7_6QFlagsINS3_14StandardButtonEES9_(
    QDesignerDialogGuiInterface *self,
    QWidget *parent,
    QDesignerDialogGuiInterface::Message context,
    QMessageBox::Icon icon,
    const QString *title,
    const QString *text,
    const QString *informativeText,
    int buttons,
    QMessageBox::StandardButton defaultButton) {
  return self->message(
      parent,
      context,
      icon,
      *title,
      *text,
      *informativeText,
      QFlags<QMessageBox::StandardButton>::fromInt(buttons),
      defaultButton);
}

//  QMessageBox::StandardButton QDesignerDialogGuiInterface::message(QWidget
//      *parent, Message context, QMessageBox::Icon icon, const QString
//      &title, const QString &text, const QString &informativeText, const
//      QString &detailedText, QMessageBox::StandardButtons buttons,
//      QMessageBox::StandardButton defaultButton)
extern "C" Q_DECL_EXPORT
QMessageBox::StandardButton ritual_ZN27QDesignerDialogGuiInterface7messageEP7QWidgetNS_7MessageEN11QMessageBox4IconERK7QStringS7_S7_S7_6QFlagsINS3_14StandardButtonEES9_(
    QDesignerDialogGuiInterface *self,
    QWidget *parent,
    QDesignerDialogGuiInterface::Message context,
    QMessageBox::Icon icon,
    const QString *title,
    const QString *text,
    const QString *informativeText,
    const QString *detailedText,
    int buttons,
    QMessageBox::StandardButton defaultButton) {
  return self->message(
      parent,
      context,
      icon,
      *title,
      *text,
      *informativeText,
      *detailedText,
      QFlags<QMessageBox::StandardButton>::fromInt(buttons),
      defaultButton);
}

//  QString QDesignerDialogGuiInterface::getExistingDirectory(QWidget
//      *parent, const QString &caption, const QString &dir,
//      QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN27QDesignerDialogGuiInterface20getExistingDirectoryEP7QWidgetRK7QStringS4_6QFlagsIN11QFileDialog6OptionEE(
    QDesignerDialogGuiInterface *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    int options) {
  return new QString(
      self->getExistingDirectory(
          parent,
          *caption,
          *dir,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  QString QDesignerDialogGuiInterface::getOpenFileName(QWidget *parent,
//      const QString &caption, const QString &dir, const QString &filter,
//      QString *selectedFilter, QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN27QDesignerDialogGuiInterface15getOpenFileNameEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsIN11QFileDialog6OptionEE(
    QDesignerDialogGuiInterface *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QString(
      self->getOpenFileName(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  QString QDesignerDialogGuiInterface::getOpenImageFileName(QWidget
//      *parent, const QString &caption, const QString &dir, const QString
//      &filter, QString *selectedFilter, QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN27QDesignerDialogGuiInterface20getOpenImageFileNameEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsIN11QFileDialog6OptionEE(
    QDesignerDialogGuiInterface *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QString(
      self->getOpenImageFileName(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  QStringList QDesignerDialogGuiInterface::getOpenFileNames(QWidget
//      *parent, const QString &caption, const QString &dir, const QString
//      &filter, QString *selectedFilter, QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN27QDesignerDialogGuiInterface16getOpenFileNamesEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsIN11QFileDialog6OptionEE(
    QDesignerDialogGuiInterface *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QList<QString>(
      self->getOpenFileNames(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  QStringList QDesignerDialogGuiInterface::getOpenImageFileNames(QWidget
//      *parent, const QString &caption, const QString &dir, const QString
//      &filter, QString *selectedFilter, QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN27QDesignerDialogGuiInterface21getOpenImageFileNamesEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsIN11QFileDialog6OptionEE(
    QDesignerDialogGuiInterface *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QList<QString>(
      self->getOpenImageFileNames(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  QString QDesignerDialogGuiInterface::getSaveFileName(QWidget *parent,
//      const QString &caption, const QString &dir, const QString &filter,
//      QString *selectedFilter, QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN27QDesignerDialogGuiInterface15getSaveFileNameEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsIN11QFileDialog6OptionEE(
    QDesignerDialogGuiInterface *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QString(
      self->getSaveFileName(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  a Python function taken by a CuteQDesignerDialogGuiInterface, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDesignerDialogGuiInterface(
    QDesignerDialogGuiInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDesignerDialogGuiInterface *>(self)->take(key, call);
}

//  QString QDesignerDialogGuiInterface::getOpenImageFileName(QWidget
//      *parent, const QString &caption, const QString &dir, const QString
//      &filter, QString *selectedFilter, QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZN27QDesignerDialogGuiInterface20getOpenImageFileNameEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsIN11QFileDialog6OptionEE(
    QDesignerDialogGuiInterface *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QString(
      self->QDesignerDialogGuiInterface::getOpenImageFileName(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QDesignerDialogGuiInterface::QDesignerDialogGuiInterface()
extern "C" Q_DECL_EXPORT
QDesignerDialogGuiInterface *ritual_ZN27QDesignerDialogGuiInterfaceC1Ev() {
  return new CuteQDesignerDialogGuiInterface();
}

//  QStringList QDesignerDialogGuiInterface::getOpenImageFileNames(QWidget
//      *parent, const QString &caption, const QString &dir, const QString
//      &filter, QString *selectedFilter, QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZN27QDesignerDialogGuiInterface21getOpenImageFileNamesEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsIN11QFileDialog6OptionEE(
    QDesignerDialogGuiInterface *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QList<QString>(
      self->QDesignerDialogGuiInterface::getOpenImageFileNames(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QDesignerDialogGuiInterface, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDesignerDialogGuiInterface() {
  return new QMetaType(QMetaType::fromType<QDesignerDialogGuiInterface>());
}
