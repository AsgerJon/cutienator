//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/qanimationclipdata.h, Qt 6.12.0. Changes made here are
//  lost, save 'ritual_cute_animation_clip_data_channel_at', for
//  QAnimationClipData.__getitem__, and
//  'ritual_cute_animation_clip_data_reverse_iterator_at', '_minus',
//  '_equal', '_step' and '_plus', for
//  QAnimationClipData.const_reverse_iterator, written by hand on 2026-12-12
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <Qt3DAnimation/qanimationclipdata.h>
#include <QtCore/qstring.h>
#include <Qt3DAnimation/qchannel.h>
#include <Qt3DAnimation/Qt3DAnimation>

//  Qt3DAnimation::QAnimationClipData::QAnimationClipData()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipData *ritual_ZN13Qt3DAnimation18QAnimationClipDataC1Ev() {
  return new Qt3DAnimation::QAnimationClipData();
}

//  Qt3DAnimation::QAnimationClipData::QAnimationClipData(const
//      QAnimationClipData &a0)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipData *ritual_ZN13Qt3DAnimation18QAnimationClipDataC1ERKS0_(
    const Qt3DAnimation::QAnimationClipData *a0) {
  return new Qt3DAnimation::QAnimationClipData(*a0);
}

//  QAnimationClipData &Qt3DAnimation::QAnimationClipData::operator=(const
//      QAnimationClipData &a0)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipData *ritual_ZN13Qt3DAnimation18QAnimationClipDataaSERKS0_(
    Qt3DAnimation::QAnimationClipData *self,
    const Qt3DAnimation::QAnimationClipData *a0) {
  return &(self->operator=(*a0));
}

//  Qt3DAnimation::QAnimationClipData::~QAnimationClipData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QAnimationClipDataD1Ev(
    Qt3DAnimation::QAnimationClipData *self) {
  delete self;
}

//  void Qt3DAnimation::QAnimationClipData::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QAnimationClipData7setNameERK7QString(
    Qt3DAnimation::QAnimationClipData *self,
    const QString *name) {
  self->setName(*name);
}

//  QString Qt3DAnimation::QAnimationClipData::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13Qt3DAnimation18QAnimationClipData4nameEv(
    const Qt3DAnimation::QAnimationClipData *self) {
  return new QString(self->name());
}

//  int Qt3DAnimation::QAnimationClipData::channelCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13Qt3DAnimation18QAnimationClipData12channelCountEv(
    const Qt3DAnimation::QAnimationClipData *self) {
  return self->channelCount();
}

//  void Qt3DAnimation::QAnimationClipData::appendChannel(const QChannel &c)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QAnimationClipData13appendChannelERKNS_8QChannelE(
    Qt3DAnimation::QAnimationClipData *self,
    const Qt3DAnimation::QChannel *c) {
  self->appendChannel(*c);
}

//  void Qt3DAnimation::QAnimationClipData::insertChannel(int index, const
//      QChannel &c)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QAnimationClipData13insertChannelEiRKNS_8QChannelE(
    Qt3DAnimation::QAnimationClipData *self,
    int index,
    const Qt3DAnimation::QChannel *c) {
  self->insertChannel(index, *c);
}

//  void Qt3DAnimation::QAnimationClipData::removeChannel(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QAnimationClipData13removeChannelEi(
    Qt3DAnimation::QAnimationClipData *self,
    int index) {
  self->removeChannel(index);
}

//  void Qt3DAnimation::QAnimationClipData::clearChannels()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QAnimationClipData13clearChannelsEv(
    Qt3DAnimation::QAnimationClipData *self) {
  self->clearChannels();
}

//  bool Qt3DAnimation::QAnimationClipData::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13Qt3DAnimation18QAnimationClipData7isValidEv(
    const Qt3DAnimation::QAnimationClipData *self) {
  return self->isValid();
}

//  const_iterator Qt3DAnimation::QAnimationClipData::begin() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipData::const_iterator ritual_ZNK13Qt3DAnimation18QAnimationClipData5beginEv(
    const Qt3DAnimation::QAnimationClipData *self) {
  return self->begin();
}

//  const_iterator Qt3DAnimation::QAnimationClipData::cbegin() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipData::const_iterator ritual_ZNK13Qt3DAnimation18QAnimationClipData6cbeginEv(
    const Qt3DAnimation::QAnimationClipData *self) {
  return self->cbegin();
}

//  const_iterator Qt3DAnimation::QAnimationClipData::end() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipData::const_iterator ritual_ZNK13Qt3DAnimation18QAnimationClipData3endEv(
    const Qt3DAnimation::QAnimationClipData *self) {
  return self->end();
}

//  const_iterator Qt3DAnimation::QAnimationClipData::cend() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipData::const_iterator ritual_ZNK13Qt3DAnimation18QAnimationClipData4cendEv(
    const Qt3DAnimation::QAnimationClipData *self) {
  return self->cend();
}

//  const_reverse_iterator Qt3DAnimation::QAnimationClipData::rbegin() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipData::const_reverse_iterator *ritual_ZNK13Qt3DAnimation18QAnimationClipData6rbeginEv(
    const Qt3DAnimation::QAnimationClipData *self) {
  return new Qt3DAnimation::QAnimationClipData::const_reverse_iterator(
      self->rbegin());
}

//  const_reverse_iterator Qt3DAnimation::QAnimationClipData::crbegin() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipData::const_reverse_iterator *ritual_ZNK13Qt3DAnimation18QAnimationClipData7crbeginEv(
    const Qt3DAnimation::QAnimationClipData *self) {
  return new Qt3DAnimation::QAnimationClipData::const_reverse_iterator(
      self->crbegin());
}

//  const_reverse_iterator Qt3DAnimation::QAnimationClipData::rend() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipData::const_reverse_iterator *ritual_ZNK13Qt3DAnimation18QAnimationClipData4rendEv(
    const Qt3DAnimation::QAnimationClipData *self) {
  return new Qt3DAnimation::QAnimationClipData::const_reverse_iterator(
      self->rend());
}

//  const_reverse_iterator Qt3DAnimation::QAnimationClipData::crend() const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipData::const_reverse_iterator *ritual_ZNK13Qt3DAnimation18QAnimationClipData5crendEv(
    const Qt3DAnimation::QAnimationClipData *self) {
  return new Qt3DAnimation::QAnimationClipData::const_reverse_iterator(
      self->crend());
}

//  bool operator==(const QAnimationClipData &a0, const QAnimationClipData
//      &a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13Qt3DAnimationeqERKNS_18QAnimationClipDataES2_(
    const Qt3DAnimation::QAnimationClipData *a0,
    const Qt3DAnimation::QAnimationClipData *a1) {
  return operator==(*a0, *a1);
}

//  bool operator!=(const QAnimationClipData &a0, const QAnimationClipData
//      &a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13Qt3DAnimationneERKNS_18QAnimationClipDataES2_(
    const Qt3DAnimation::QAnimationClipData *a0,
    const Qt3DAnimation::QAnimationClipData *a1) {
  return operator!=(*a0, *a1);
}

//  a Qt3DAnimation::QAnimationClipData::const_reverse_iterator a ritual of
//      Qt3DAnimation::QAnimationClipData gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DAnimation_QAnimationClipData__Qt3DAnimation_QAnimationClipData_const_reverse_iterator(
    Qt3DAnimation::QAnimationClipData::const_reverse_iterator *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QAnimationClipData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QAnimationClipData() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QAnimationClipData>());
}

//  Added by hand on 2026-12-12, for QAnimationClipData.__getitem__ and so
//  for its '__iter__' and '__reversed__': the channel at a place, as C++
//  reads it through Qt's public 'const_iterator
//  Qt3DAnimation::QAnimationClipData::begin() const', a 'const QChannel *'
//  to the first of the 'channelCount()' of them, which Qt keeps one after
//  another in a QList: 'begin()[index]', copied for Python, which owns the
//  copy. Python checks the place is one from 0 up to below the count before
//  it calls this, as C++ would read past the list for any other.
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannel *ritual_cute_animation_clip_data_channel_at(
    const Qt3DAnimation::QAnimationClipData *self,
    int index) {
  return new Qt3DAnimation::QChannel(self->begin()[index]);
}

//  Added by hand on 2026-12-12, for the cute class
//  QAnimationClipData.const_reverse_iterator, Python's side of Qt's
//  'Qt3DAnimation::QAnimationClipData::const_reverse_iterator', which
//  rbegin, rend, crbegin and crend give: C++'s
//  'std::reverse_iterator<const QChannel *>', which stands at a channel and
//  goes from the last to the first. Each ritual is one operator C++ writes
//  on such an iterator, on one the rituals of rbegin and the like made with
//  'new', which the 'ritual_drop_' ritual of the iterator above removes.
//  Nothing is checked here, as in C++: Python reads no further than
//  'crend()'.

//  reference reverse_iterator::operator[](difference_type n) const: a copy
//  of the channel 'n' steps on from where the iterator stands, which Python
//  owns; with 0, C++'s '*it'.
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannel *ritual_cute_animation_clip_data_reverse_iterator_at(
    const Qt3DAnimation::QAnimationClipData::const_reverse_iterator *self,
    qsizetype n) {
  return new Qt3DAnimation::QChannel((*self)[n]);
}

//  difference_type operator-(const reverse_iterator &x, const
//      reverse_iterator &y): how many steps 'y' takes to stand where 'x'
//  stands.
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_animation_clip_data_reverse_iterator_minus(
    const Qt3DAnimation::QAnimationClipData::const_reverse_iterator *x,
    const Qt3DAnimation::QAnimationClipData::const_reverse_iterator *y) {
  return *x - *y;
}

//  bool operator==(const reverse_iterator &x, const reverse_iterator &y)
extern "C" Q_DECL_EXPORT
bool ritual_cute_animation_clip_data_reverse_iterator_equal(
    const Qt3DAnimation::QAnimationClipData::const_reverse_iterator *x,
    const Qt3DAnimation::QAnimationClipData::const_reverse_iterator *y) {
  return *x == *y;
}

//  reverse_iterator &reverse_iterator::operator+=(difference_type n): 'n'
//  steps on, back with 'n' below 0, as 'operator-=(-n)'; '++' is 1, '--'
//  is -1.
extern "C" Q_DECL_EXPORT
void ritual_cute_animation_clip_data_reverse_iterator_step(
    Qt3DAnimation::QAnimationClipData::const_reverse_iterator *self,
    qsizetype n) {
  *self += n;
}

//  reverse_iterator reverse_iterator::operator+(difference_type n) const:
//  a new iterator 'n' steps on, back with 'n' below 0, as 'operator-(-n)',
//  which the 'ritual_drop_' ritual above removes.
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationClipData::const_reverse_iterator *
ritual_cute_animation_clip_data_reverse_iterator_plus(
    const Qt3DAnimation::QAnimationClipData::const_reverse_iterator *self,
    qsizetype n) {
  return new Qt3DAnimation::QAnimationClipData::const_reverse_iterator(
      *self + n);
}
