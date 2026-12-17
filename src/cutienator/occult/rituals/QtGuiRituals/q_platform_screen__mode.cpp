//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QPlatformScreen::Mode, a struct Qt writes inside QPlatformScreen: a size
//  and a refresh rate a screen can be set to. Qt declares it in
//  'qpa/qplatformscreen.h' and gives its objects in
//  'QPlatformScreen::modes'. It has data members alone, each read and
//  written by rituals of its own; the member that is a class of Qt is read
//  in place. The last five are those of 'QList<QPlatformScreen::Mode>', the
//  list of them. The dev tooling writes no ritual file for a class of that
//  folder.
#include <QtGui/qpa/qplatformscreen.h>
#include <QtCore/qlist.h>
#include <QtCore/qsize.h>

//  QPlatformScreen::Mode::Mode(), which the compiler writes
//  Qt's declaration sets no refresh rate: the '{}' here makes it 0.
extern "C" Q_DECL_EXPORT
QPlatformScreen::Mode *ritual_cute_platform_screen_mode_new() {
  return new QPlatformScreen::Mode{};
}

//  QPlatformScreen::Mode::Mode(const QPlatformScreen::Mode &other), which
//      the compiler writes
extern "C" Q_DECL_EXPORT
QPlatformScreen::Mode *ritual_cute_platform_screen_mode_copy(
    const QPlatformScreen::Mode *other) {
  return new QPlatformScreen::Mode(*other);
}

//  QPlatformScreen::Mode::~Mode(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_screen_mode_drop(QPlatformScreen::Mode *self) {
  delete self;
}

//  reads the data member QSize QPlatformScreen::Mode::size
//  Gives the address of the member itself, inside the struct.
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_platform_screen_mode_size(QPlatformScreen::Mode *self) {
  return &self->size;
}

//  writes the data member QSize QPlatformScreen::Mode::size
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_screen_mode_set_size(
    QPlatformScreen::Mode *self,
    const QSize *value) {
  self->size = *value;
}

//  reads the data member qreal QPlatformScreen::Mode::refreshRate
extern "C" Q_DECL_EXPORT
double ritual_cute_platform_screen_mode_refresh_rate(
    const QPlatformScreen::Mode *self) {
  return self->refreshRate;
}

//  writes the data member qreal QPlatformScreen::Mode::refreshRate
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_screen_mode_set_refresh_rate(
    QPlatformScreen::Mode *self,
    double value) {
  self->refreshRate = value;
}

//  QList<QPlatformScreen::Mode>::QList()
extern "C" Q_DECL_EXPORT
QList<QPlatformScreen::Mode> *ritual_cute_platform_screen_mode_list_make() {
  return new QList<QPlatformScreen::Mode>();
}

//  the QMetaType of QList<QPlatformScreen::Mode>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_platform_screen_mode_list_meta_type() {
  return new QMetaType(
      QMetaType::fromType<QList<QPlatformScreen::Mode>>());
}

//  the QMetaSequence of QList<QPlatformScreen::Mode>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_platform_screen_mode_list_meta_sequence() {
  return new QMetaSequence(
      QMetaSequence::fromContainer<QList<QPlatformScreen::Mode>>());
}

//  void QList<QPlatformScreen::Mode>::append(const QPlatformScreen::Mode
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_screen_mode_list_add(
    QList<QPlatformScreen::Mode> *self,
    const QPlatformScreen::Mode *element) {
  self->append(*element);
}

//  qsizetype QList<QPlatformScreen::Mode>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_platform_screen_mode_list_size(
    const QList<QPlatformScreen::Mode> *self) {
  return self->size();
}

//  const QPlatformScreen::Mode &QList<QPlatformScreen::Mode>::at(qsizetype
//      i) const
//  Gives a copy, which Python owns.
extern "C" Q_DECL_EXPORT
QPlatformScreen::Mode *ritual_cute_platform_screen_mode_list_at(
    const QList<QPlatformScreen::Mode> *self,
    long long index) {
  return new QPlatformScreen::Mode(self->at(index));
}

//  QList<QPlatformScreen::Mode>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_screen_mode_list_drop(
    QList<QPlatformScreen::Mode> *self) {
  delete self;
}
